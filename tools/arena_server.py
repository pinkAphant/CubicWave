#!/usr/bin/env python3
"""Kolmogorov Arena Voter — zero-dependency local server for voting Night Factory renders.

Serves `tools/arena.html`, indexes all raw + RGB555 pairs in `renders/night_factory/`,
persists votes atomically to `renders/night_factory/votes.json`, syncs winners into
`style_studio/data/`, and exports paired `.png` + `.txt` LoRA Round-2 training bundles
(`LoRAs/round2/{cars,people,world}` + `.zip` archives ready for `fal-ai/krea-2-trainer` or Draw Things).

Run:
    python3 tools/arena_server.py --port 8790
"""

from __future__ import annotations

import argparse
import json
import mimetypes
import shutil
import subprocess
import sys
import threading
import time
import zipfile
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlparse

ROOT = Path(__file__).resolve().parents[1]
NIGHT_DIR = ROOT / "renders" / "night_factory"
VOTES_FILE = NIGHT_DIR / "votes.json"
ARENA_HTML = ROOT / "tools" / "arena.html"
ROUND1_DIR = ROOT / "LoRAs" / "round1"
ROUND2_DIR = ROOT / "LoRAs" / "round2"
STYLE_STUDIO_DATA = ROOT / "style_studio" / "data"

LOCK = threading.Lock()
VALID_VOTES = ("unvoted", "keep", "superlike", "drop")
DECK_TO_R1_SUBDIR = {"cars": "car", "people": "person", "world": "world"}
DECK_TO_TRAIN_NAME = {"cars": "vehicle", "people": "person", "world": "landscape"}


def _rel_or_str(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(ROOT))
    except ValueError:
        return str(path)


def load_votes(votes_path: Path = VOTES_FILE) -> dict[str, dict]:
    if not votes_path.is_file():
        return {}
    try:
        data = json.loads(votes_path.read_text())
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def save_votes(votes: dict[str, dict], votes_path: Path = VOTES_FILE) -> None:
    votes_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = votes_path.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(votes, indent=2, sort_keys=True) + "\n")
    tmp.replace(votes_path)


def scan_items(night_dir: Path = NIGHT_DIR, votes_path: Path = VOTES_FILE) -> list[dict]:
    """Build unified item list from receipts (or fallback PNG scan) merged with saved votes."""
    votes = load_votes(votes_path)
    receipts_dir = night_dir / "receipts"
    items: list[dict] = []

    if receipts_dir.is_dir():
        for rec_path in sorted(receipts_dir.glob("*.json")):
            try:
                rec = json.loads(rec_path.read_text())
            except Exception:
                continue
            job_id = rec.get("job_id") or rec_path.stem
            deck = rec.get("deck", "world")
            category = rec.get("category", "unknown")
            mode = rec.get("mode", "normal")
            prompt = rec.get("prompt", "")
            archetype = rec.get("archetype_id", job_id)
            cycle = rec.get("cycle", 0)

            for variant_key, rel_field in (("raw", "raw_png"), ("rgb555", "rgb555_png")):
                rel_str = rec.get(rel_field)
                if not rel_str:
                    continue
                abs_png = ROOT / rel_str
                if not abs_png.is_file():
                    continue
                item_id = f"{job_id}__{variant_key}"
                v_entry = votes.get(item_id, {})
                items.append({
                    "id": item_id,
                    "pair_id": job_id,
                    "variant": variant_key,
                    "cycle": cycle,
                    "mode": mode,
                    "deck": deck,
                    "category": category,
                    "archetype_id": archetype,
                    "prompt": v_entry.get("caption") or prompt,
                    "default_prompt": prompt,
                    "rel_path": str(abs_png.relative_to(night_dir)),
                    "vote": v_entry.get("vote", "unvoted"),
                    "updated_at": v_entry.get("updated_at", 0),
                })
    return items


def export_round2_datasets(
    *,
    include_round1: bool = True,
    only_superlikes: bool = False,
    night_dir: Path = NIGHT_DIR,
    votes_path: Path = VOTES_FILE,
    out_root: Path = ROUND2_DIR,
) -> dict:
    """Export voted winners (+ optional Round-1 gold set) into paired PNG+TXT folders & zips."""
    accepted = ("superlike",) if only_superlikes else ("keep", "superlike")
    items = scan_items(night_dir=night_dir, votes_path=votes_path)
    chosen = [it for it in items if it["vote"] in accepted]

    out_root.mkdir(parents=True, exist_ok=True)
    summary: dict[str, dict] = {}

    for deck in ("cars", "people", "world"):
        deck_dir = out_root / deck
        if deck_dir.exists():
            shutil.rmtree(deck_dir)
        deck_dir.mkdir(parents=True, exist_ok=True)

        written_new = 0
        written_r1 = 0

        if include_round1 and ROUND1_DIR.is_dir():
            r1_sub = ROUND1_DIR / DECK_TO_R1_SUBDIR[deck]
            if r1_sub.is_dir():
                for png in sorted(r1_sub.glob("*.png")):
                    txt = png.with_suffix(".txt")
                    stem = f"r1_{png.stem}"
                    shutil.copy2(png, deck_dir / f"{stem}.png")
                    cap = txt.read_text().strip() if txt.is_file() else ""
                    (deck_dir / f"{stem}.txt").write_text(cap + "\n")
                    written_r1 += 1

        deck_items = [it for it in chosen if it["deck"] == deck]
        # Order superlikes first
        deck_items.sort(key=lambda x: (0 if x["vote"] == "superlike" else 1, x["id"]))
        for idx, it in enumerate(deck_items, 1):
            src_png = night_dir / it["rel_path"]
            if not src_png.is_file():
                continue
            stem = f"r2_{idx:03d}_{it['id']}"
            shutil.copy2(src_png, deck_dir / f"{stem}.png")
            (deck_dir / f"{stem}.txt").write_text(it["prompt"].strip() + "\n")
            written_new += 1

        total = written_r1 + written_new
        zip_name = f"kolmogorov-{DECK_TO_TRAIN_NAME[deck]}-round2.zip"
        zip_path = out_root / zip_name
        if zip_path.exists():
            zip_path.unlink()
        if total > 0:
            with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_STORED) as zf:
                for f in sorted(deck_dir.iterdir()):
                    if f.is_file():
                        zf.write(f, f.name)

        summary[deck] = {
            "round1_anchors": written_r1,
            "voted_winners": written_new,
            "total_pairs": total,
            "folder": _rel_or_str(deck_dir),
            "zip": _rel_or_str(zip_path) if total > 0 else None,
        }

    manifest_path = out_root / "round2_manifest.json"
    manifest_path.write_text(json.dumps({
        "exported_at": int(time.time()),
        "include_round1": include_round1,
        "only_superlikes": only_superlikes,
        "decks": summary,
    }, indent=2) + "\n")
    return {"out_root": _rel_or_str(out_root), "decks": summary}


def sync_to_style_studio(
    *,
    night_dir: Path = NIGHT_DIR,
    votes_path: Path = VOTES_FILE,
    studio_data: Path = STYLE_STUDIO_DATA,
) -> dict:
    """Copy kept/superliked Arena items into style_studio/data/cards.json + images/."""
    items = scan_items(night_dir=night_dir, votes_path=votes_path)
    chosen = [it for it in items if it["vote"] in ("keep", "superlike")]
    img_dir = studio_data / "images"
    cards_file = studio_data / "cards.json"
    img_dir.mkdir(parents=True, exist_ok=True)

    existing_cards: list[dict] = []
    if cards_file.is_file():
        try:
            existing_cards = json.loads(cards_file.read_text())
        except Exception:
            existing_cards = []
    by_id = {c["id"]: c for c in existing_cards if isinstance(c, dict) and "id" in c}

    added = 0
    updated = 0
    now = int(time.time())
    for it in chosen:
        cid = f"nf_{it['id']}"
        fname = f"{cid}.png"
        src = night_dir / it["rel_path"]
        if not src.is_file():
            continue
        dst = img_dir / fname
        if not dst.exists():
            shutil.copy2(src, dst)
        status = "superlike" if it["vote"] == "superlike" else "like"
        card_obj = {
            "id": cid,
            "name": f"{it['archetype_id']} ({it['variant']})",
            "vibe": it["prompt"],
            "model": f"krea2_lora:{it['mode']}:{it['variant']}",
            "image": fname,
            "status": status,
            "deck": it["deck"],
            "created_at": now,
        }
        if cid in by_id:
            by_id[cid].update(card_obj)
            updated += 1
        else:
            existing_cards.insert(0, card_obj)
            by_id[cid] = card_obj
            added += 1

    tmp = cards_file.with_suffix(".tmp")
    tmp.write_text(json.dumps(existing_cards, indent=2) + "\n")
    tmp.replace(cards_file)
    return {"added": added, "updated": updated, "total_studio_cards": len(existing_cards)}


class ArenaHandler(BaseHTTPRequestHandler):
    def log_message(self, fmt: str, *args) -> None:
        return

    def _send_json(self, payload: dict, status: HTTPStatus = HTTPStatus.OK) -> None:
        raw = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(raw)

    def _send_file(self, path: Path, download_name: str | None = None) -> None:
        if not path.is_file():
            self.send_error(HTTPStatus.NOT_FOUND)
            return
        ctype = mimetypes.guess_type(str(path))[0] or "application/octet-stream"
        data = path.read_bytes()
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        if download_name:
            self.send_header("Content-Disposition", f'attachment; filename="{download_name}"')
        else:
            self.send_header("Cache-Control", "public, max-age=3600")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        p = parsed.path
        if p in ("/", "/index.html"):
            if not ARENA_HTML.is_file():
                self.send_error(HTTPStatus.NOT_FOUND)
                return
            raw = ARENA_HTML.read_bytes()
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(raw)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(raw)
            return

        if p == "/api/items":
            items = scan_items()
            counts = {"total": len(items), "unvoted": 0, "keep": 0, "superlike": 0, "drop": 0}
            deck_kept = {"cars": 0, "people": 0, "world": 0}
            for it in items:
                v = it["vote"]
                counts[v] = counts.get(v, 0) + 1
                if v in ("keep", "superlike") and it["deck"] in deck_kept:
                    deck_kept[it["deck"]] += 1
            self._send_json({"items": items, "counts": counts, "deck_kept": deck_kept})
            return

        if p.startswith("/media/"):
            rel = unquote(p[len("/media/") :]).lstrip("/")
            candidate = (NIGHT_DIR / rel).resolve()
            if not str(candidate).startswith(str(NIGHT_DIR.resolve())):
                self.send_error(HTTPStatus.FORBIDDEN)
                return
            self._send_file(candidate)
            return

        if p == "/api/download-zip":
            qs = parse_qs(parsed.query)
            deck = (qs.get("deck") or ["cars"])[0]
            if deck not in DECK_TO_TRAIN_NAME:
                self.send_error(HTTPStatus.BAD_REQUEST)
                return
            zip_name = f"kolmogorov-{DECK_TO_TRAIN_NAME[deck]}-round2.zip"
            zip_path = ROUND2_DIR / zip_name
            if not zip_path.is_file():
                export_round2_datasets()
            self._send_file(zip_path, download_name=zip_name)
            return

        self.send_error(HTTPStatus.NOT_FOUND)

    def do_POST(self) -> None:
        parsed = urlparse(self.path)
        p = parsed.path
        length = int(self.headers.get("Content-Length", "0"))
        body = json.loads(self.rfile.read(length).decode("utf-8")) if length > 0 else {}

        try:
            if p == "/api/vote":
                updates = body.get("updates")
                if not updates:
                    updates = [{"id": body.get("id"), "vote": body.get("vote"), "caption": body.get("caption")}]
                now = int(time.time())
                with LOCK:
                    votes = load_votes()
                    for u in updates:
                        iid = u.get("id")
                        if not iid:
                            continue
                        cur = votes.get(iid, {})
                        v = u.get("vote")
                        if v in VALID_VOTES:
                            cur["vote"] = v
                        if u.get("caption") is not None:
                            cur["caption"] = str(u["caption"]).strip()
                        cur["updated_at"] = now
                        votes[iid] = cur
                    save_votes(votes)
                self._send_json({"ok": True})
                return

            if p == "/api/export-round2":
                include_r1 = bool(body.get("include_round1", True))
                only_super = bool(body.get("only_superlikes", False))
                reveal = bool(body.get("reveal", False))
                with LOCK:
                    res = export_round2_datasets(include_round1=include_r1, only_superlikes=only_super)
                if reveal:
                    try:
                        subprocess.Popen(["open", str(ROUND2_DIR)])
                    except Exception:
                        pass
                self._send_json(res)
                return

            if p == "/api/sync-style-studio":
                with LOCK:
                    res = sync_to_style_studio()
                self._send_json(res)
                return

            self.send_error(HTTPStatus.NOT_FOUND)
        except Exception as exc:  # noqa: BLE001
            self._send_json({"error": str(exc)}, status=HTTPStatus.INTERNAL_SERVER_ERROR)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8790)
    args = parser.parse_args(argv)

    srv = ThreadingHTTPServer((args.host, args.port), ArenaHandler)
    print(f"Kolmogorov Arena Voter -> http://{args.host}:{args.port}", flush=True)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
