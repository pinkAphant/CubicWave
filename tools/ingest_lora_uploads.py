#!/usr/bin/env python3
"""Ingest user-curated images into CubicWave's Kolmogorov Round-2 LoRA dataset & Riff Studio.

Zero heavy dependencies (uses stdlib + Pillow):
- Converts each source image to lossless RGB `.png` at its exact native aspect ratio.
- Writes paired `<slug>.png` + `<slug>.txt` + SHA-256 receipts into `LoRAs/round2_curated/<deck>/`.
- Registers each item as `vote="superlike"` in `renders/riff_studio/state.json` (+ `renders/riff_studio/images/`)
  so Riff Studio (`tools/riff_studio.py`) shows them immediately.
- Rebuilds `LoRAs/round2/<deck>/` and `LoRAs/round2/kolmogorov-<target>-round2.zip` merging Round-1 anchors,
  Arena winners, and Riff Studio / curated superlikes with zero orphans.
"""

from __future__ import annotations

import hashlib
import json
import shutil
import sys
import time
import zipfile
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
CURATED_ROOT = ROOT / "LoRAs" / "round2_curated"
ROUND1_DIR = ROOT / "LoRAs" / "round1"
ROUND2_DIR = ROOT / "LoRAs" / "round2"
RIFF_DIR = ROOT / "renders" / "riff_studio"
IMAGES_DIR = RIFF_DIR / "images"
STATE_FILE = RIFF_DIR / "state.json"
NIGHT_DIR = ROOT / "renders" / "night_factory"
NIGHT_VOTES = NIGHT_DIR / "votes.json"

DECK_TO_R1 = {"cars": "car", "people": "person", "world": "world"}
DECK_TO_TRAIN = {"cars": "vehicle", "people": "person", "world": "landscape"}
DEFAULT_STYLE_TAIL = (
    "Low-poly real-time 3D game screenshot with blunt faceted geometry, "
    "dense chunky point-sampled pixel textures on every surface, "
    "hard aliased edges and bright clear light."
)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_riff_state() -> dict:
    IMAGES_DIR.mkdir(parents=True, exist_ok=True)
    if STATE_FILE.is_file():
        try:
            data = json.loads(STATE_FILE.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                data.setdefault("batches", [])
                data.setdefault("items", {})
                data.setdefault("stats", {"gcp_images": 0, "fal_images": 0, "est_gcp_usd": 0.0})
                return data
        except Exception:
            pass
    return {"batches": [], "items": {}, "stats": {"gcp_images": 0, "fal_images": 0, "est_gcp_usd": 0.0}}


def save_riff_state(state: dict) -> None:
    IMAGES_DIR.mkdir(parents=True, exist_ok=True)
    tmp = STATE_FILE.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
    tmp.replace(STATE_FILE)


def rebuild_round2_bundles() -> dict:
    from tools.arena_server import scan_items

    arena_items = scan_items(night_dir=NIGHT_DIR, votes_path=NIGHT_VOTES)
    arena_chosen = [it for it in arena_items if it["vote"] in ("keep", "superlike")]

    by_pair: dict[str, list[dict]] = {}
    for it in arena_chosen:
        by_pair.setdefault(it["pair_id"], []).append(it)
    deduped_arena: list[dict] = []
    for group in by_pair.values():
        group.sort(key=lambda x: (0 if x["vote"] == "superlike" else 1, 0 if x["variant"] == "raw" else 1))
        deduped_arena.append(group[0])

    st = load_riff_state()
    riff_chosen = [
        it for it in st["items"].values()
        if it.get("vote") in ("keep", "superlike") and (IMAGES_DIR / it["filename"]).is_file()
    ]
    riff_chosen.sort(key=lambda x: (0 if x.get("vote") == "superlike" else 1, x.get("created_at", 0), x["id"]))

    ROUND2_DIR.mkdir(parents=True, exist_ok=True)
    summary: dict[str, dict] = {}

    for deck in ("cars", "people", "world"):
        deck_dir = ROUND2_DIR / deck
        if deck_dir.exists():
            shutil.rmtree(deck_dir)
        deck_dir.mkdir(parents=True, exist_ok=True)

        seen_hashes: set[str] = set()
        n_r1 = n_arena = n_riff = 0

        r1_sub = ROUND1_DIR / DECK_TO_R1[deck]
        if r1_sub.is_dir():
            for png in sorted(r1_sub.glob("*.png")):
                h = sha256_bytes(png.read_bytes())
                seen_hashes.add(h)
                txt = png.with_suffix(".txt")
                stem = f"r1_{png.stem}"
                shutil.copy2(png, deck_dir / f"{stem}.png")
                cap = txt.read_text(encoding="utf-8").strip() if txt.is_file() else DEFAULT_STYLE_TAIL
                (deck_dir / f"{stem}.txt").write_text(cap + "\n", encoding="utf-8")
                n_r1 += 1

        for idx, it in enumerate([a for a in deduped_arena if a["deck"] == deck], 1):
            src = NIGHT_DIR / it["rel_path"]
            if not src.is_file():
                continue
            h = sha256_bytes(src.read_bytes())
            if h in seen_hashes:
                continue
            seen_hashes.add(h)
            stem = f"r2a_{idx:03d}_{it['id']}"
            shutil.copy2(src, deck_dir / f"{stem}.png")
            (deck_dir / f"{stem}.txt").write_text(it["prompt"].strip() + "\n", encoding="utf-8")
            n_arena += 1

        for idx, it in enumerate([r for r in riff_chosen if r.get("deck") == deck], 1):
            src = IMAGES_DIR / it["filename"]
            h = sha256_bytes(src.read_bytes())
            if h in seen_hashes:
                continue
            seen_hashes.add(h)
            stem = f"r2fresh_{idx:03d}_{it['id']}"
            shutil.copy2(src, deck_dir / f"{stem}.png")
            (deck_dir / f"{stem}.txt").write_text(it["caption"].strip() + "\n", encoding="utf-8")
            n_riff += 1

        total = n_r1 + n_arena + n_riff
        zip_name = f"kolmogorov-{DECK_TO_TRAIN[deck]}-round2.zip"
        zip_path = ROUND2_DIR / zip_name
        if zip_path.exists():
            zip_path.unlink()
        if total > 0:
            with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_STORED) as zf:
                for f in sorted(deck_dir.iterdir()):
                    if f.is_file():
                        zf.write(f, f.name)

        summary[deck] = {
            "round1_anchors": n_r1,
            "arena_curated": n_arena,
            "fresh_curated_added": n_riff,
            "total_pairs": total,
            "zip": str(zip_path.relative_to(ROOT)) if total > 0 else None,
        }

    manifest_out = {
        "exported_at": int(time.time()),
        "dedupe_arena_pairs": True,
        "decks": summary,
    }
    (ROUND2_DIR / "round2_manifest.json").write_text(json.dumps(manifest_out, indent=2) + "\n", encoding="utf-8")
    return manifest_out


def ingest_batch(deck: str, batch_label: str, entries: list[dict]) -> dict:
    assert deck in ("cars", "people", "world"), f"Invalid deck: {deck}"
    curated_dir = CURATED_ROOT / deck
    curated_dir.mkdir(parents=True, exist_ok=True)
    IMAGES_DIR.mkdir(parents=True, exist_ok=True)

    manifest_path = curated_dir / "manifest.json"
    manifest: list[dict] = []
    if manifest_path.is_file():
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        except Exception:
            manifest = []
    by_slug = {m["slug"]: m for m in manifest if isinstance(m, dict) and "slug" in m}

    st = load_riff_state()
    now = int(time.time())
    batch_id = f"upload_{deck}_{now}"
    batch_item_ids: list[str] = []
    ingested: list[dict] = []

    for entry in entries:
        slug = entry["slug"]
        src = Path(entry["src"])
        caption = entry["caption"].strip()
        if not src.is_file():
            raise FileNotFoundError(f"Missing source image: {src}")

        src_sha = sha256_bytes(src.read_bytes())
        dst_png = curated_dir / f"{slug}.png"
        dst_txt = curated_dir / f"{slug}.txt"

        with Image.open(src) as im:
            rgb = im.convert("RGB")
            width, height = rgb.size
            rgb.save(dst_png, "PNG", optimize=True)

        dst_txt.write_text(caption + "\n", encoding="utf-8")
        png_sha = sha256_bytes(dst_png.read_bytes())

        rec = {
            "slug": slug,
            "deck": deck,
            "width": width,
            "height": height,
            "source_name": src.name,
            "source_sha256": src_sha,
            "png_sha256": png_sha,
            "caption": caption,
            "ingested_at": now,
        }
        by_slug[slug] = rec

        riff_fname = f"{slug}.png"
        shutil.copy2(dst_png, IMAGES_DIR / riff_fname)
        st["items"][slug] = {
            "id": slug,
            "batch_id": batch_id,
            "slot": len(batch_item_ids),
            "deck": deck,
            "engine": "curated_upload",
            "filename": riff_fname,
            "url": f"/images/{riff_fname}",
            "caption": caption,
            "prompt_core": caption,
            "style_tail": "",
            "seed": 0,
            "vote": "superlike",
            "sref_ids": [],
            "parent_item_id": "",
            "vary_mode": "curated_upload",
            "width": width,
            "height": height,
            "png_sha256": png_sha,
            "created_at": now,
        }
        batch_item_ids.append(slug)
        ingested.append(rec)

    st["batches"] = [b for b in st["batches"] if not set(b.get("item_ids", [])).issubset(set(batch_item_ids))]
    st["batches"].insert(0, {
        "id": batch_id,
        "deck": deck,
        "engine": "curated_upload",
        "prompt_core": batch_label,
        "prime_prefix": "",
        "custom_instruction": "",
        "style_tail": "",
        "sref_ids": [],
        "parent_item_id": "",
        "vary_mode": "curated_upload",
        "item_ids": batch_item_ids,
        "elapsed_sec": 0.0,
        "errors": [],
        "created_at": now,
    })
    save_riff_state(st)

    merged_manifest = sorted(by_slug.values(), key=lambda x: x["slug"])
    manifest_path.write_text(json.dumps(merged_manifest, indent=2) + "\n", encoding="utf-8")

    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    export_summary = rebuild_round2_bundles()
    return {
        "ingested_count": len(ingested),
        "curated_dir": str(curated_dir.relative_to(ROOT)),
        "items": [{"slug": r["slug"], "size": f"{r['width']}x{r['height']}"} for r in ingested],
        "round2_export": export_summary["decks"][deck],
    }


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python tools/ingest_lora_uploads.py <spec.json>")
    spec = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    out = ingest_batch(spec["deck"], spec["batch_label"], spec["entries"])
    print(json.dumps(out, indent=2))
