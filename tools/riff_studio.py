#!/usr/bin/env python3
"""Kolmogorov Riff Studio — Midjourney-grade 4-Grid Riffing + --sref + Vary/Remix + Direct Round-2 LoRA Builder.

Run:
    uv run --with "google-genai>=1.0.0" --with pillow --with fal-client python3 tools/riff_studio.py --port 8795
"""

from __future__ import annotations

import argparse
import base64
import concurrent.futures
import hashlib
import io
import json
import mimetypes
import os
import random
import re
import shutil
import subprocess
import sys
import threading
import time
import urllib.request
import uuid
import zipfile
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlparse

# Force Vertex AI ADC (GCP credits) so GEMINI_API_KEY never hijacks billing
os.environ.pop("GEMINI_API_KEY", None)
os.environ.pop("GOOGLE_API_KEY", None)

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.rgb555_dither import dither_rgb555, read_rgb_png, write_rgb_png  # noqa: E402

# Load FAL_KEY if available in CubicWave/.env, style_studio/.env, or Holonoobs/.env
for _env in (ROOT / ".env", ROOT / "style_studio" / ".env", ROOT.parent.parent / "Holonoobs" / ".env"):
    if _env.is_file():
        for _line in _env.read_text().splitlines():
            _line = _line.strip()
            if _line and not _line.startswith("#") and "=" in _line:
                _k, _v = _line.split("=", 1)
                if _k.strip() == "FAL_KEY" and _v.strip() and not os.environ.get("FAL_KEY"):
                    os.environ["FAL_KEY"] = _v.strip().strip('"').strip("'")

from google import genai  # noqa: E402
from google.genai import types  # noqa: E402

try:
    from PIL import Image  # type: ignore
except ImportError:
    Image = None

try:
    import fal_client  # type: ignore
except ImportError:
    fal_client = None

PROJECT_ID = os.environ.get("VERTEX_PROJECT", "gen-lang-client-0792354516")
LOCATION = os.environ.get("VERTEX_LOCATION", "global")
MODEL_HQ = "gemini-nano-banana-2.1"
MODEL_FAST = "gemini-3.1-flash-lite-image"

RIFF_DIR = ROOT / "renders" / "riff_studio"
IMAGES_DIR = RIFF_DIR / "images"
UPLOADS_DIR = RIFF_DIR / "uploads"
STATE_FILE = RIFF_DIR / "state.json"
HTML_FILE = ROOT / "tools" / "riff_studio.html"

ROUND1_DIR = ROOT / "LoRAs" / "round1"
ROUND2_DIR = ROOT / "LoRAs" / "round2"
NIGHT_DIR = ROOT / "renders" / "night_factory"
NIGHT_VOTES = NIGHT_DIR / "votes.json"
WEIGHTS_DIR = ROOT / "Kolmogorov-LoRA" / "weights"

DECK_TO_R1 = {"cars": "car", "people": "person", "world": "world"}
DECK_TO_TRAIN = {"cars": "vehicle", "people": "person", "world": "landscape"}
DECK_TO_RECEIPT = {
    "cars": WEIGHTS_DIR / "vehicle-1000steps-1024.result.json",
    "people": WEIGHTS_DIR / "person-1000steps-1024.result.json",
    "world": WEIGHTS_DIR / "landscape-1000steps-1024.result.json",
}

DEFAULT_STYLE_TAIL = (
    "Low-poly real-time 3D game screenshot with blunt faceted geometry, "
    "dense point-sampled pixel textures on every surface, "
    "hard aliased edges and clear readable light."
)

LOCK = threading.Lock()
_CLIENT: genai.Client | None = None


def get_vertex_client() -> genai.Client:
    global _CLIENT
    if _CLIENT is None:
        _CLIENT = genai.Client(vertexai=True, project=PROJECT_ID, location=LOCATION)
    return _CLIENT


def ensure_dirs() -> None:
    IMAGES_DIR.mkdir(parents=True, exist_ok=True)
    UPLOADS_DIR.mkdir(parents=True, exist_ok=True)


def load_state() -> dict:
    ensure_dirs()
    if STATE_FILE.is_file():
        try:
            data = json.loads(STATE_FILE.read_text())
            if isinstance(data, dict):
                data.setdefault("batches", [])
                data.setdefault("items", {})
                data.setdefault("stats", {"gcp_images": 0, "fal_images": 0, "est_gcp_usd": 0.0})
                return data
        except Exception:
            pass
    return {"batches": [], "items": {}, "stats": {"gcp_images": 0, "fal_images": 0, "est_gcp_usd": 0.0}}


def save_state(state: dict) -> None:
    ensure_dirs()
    tmp = STATE_FILE.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(state, indent=2) + "\n")
    tmp.replace(STATE_FILE)


def normalize_png_1024(raw_bytes: bytes, dest: Path) -> tuple[int, int]:
    """Ensure saved output is lossless PNG (1024x1024 when square)."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    if Image is not None:
        with Image.open(io.BytesIO(raw_bytes)) as im:
            rgb = im.convert("RGB")
            if rgb.size != (1024, 1024) and rgb.size[0] == rgb.size[1]:
                rgb = rgb.resize((1024, 1024), Image.Resampling.NEAREST)
            rgb.save(dest, "PNG", optimize=True)
            return rgb.size
    dest.write_bytes(raw_bytes)
    return (1024, 1024)


def list_sref_anchors() -> list[dict]:
    """Return Round-1 1024px anchors + superliked Round-2 winners + uploaded custom srefs."""
    anchors: list[dict] = []
    if ROUND1_DIR.is_dir():
        for deck, sub in DECK_TO_R1.items():
            sub_dir = ROUND1_DIR / sub
            if not sub_dir.is_dir():
                continue
            for png in sorted(sub_dir.glob("*.png")):
                anchors.append({
                    "id": f"r1:{deck}:{png.name}",
                    "deck": deck,
                    "source": "round1",
                    "label": png.stem,
                    "url": f"/anchor/r1/{sub}/{png.name}",
                })

    # Include top superlikes from Arena votes so Nat's curated picks are 1-click --sref!
    if NIGHT_VOTES.is_file() and (NIGHT_DIR / "receipts").is_dir():
        try:
            votes = json.loads(NIGHT_VOTES.read_text())
            super_ids = [k for k, v in votes.items() if isinstance(v, dict) and v.get("vote") == "superlike"]
            for iid in sorted(super_ids)[:48]:
                if "__" not in iid:
                    continue
                job_id, variant = iid.rsplit("__", 1)
                rec_file = NIGHT_DIR / "receipts" / f"{job_id}.json"
                if not rec_file.is_file():
                    continue
                rec = json.loads(rec_file.read_text())
                rel = rec.get("rgb555_png" if variant == "rgb555" else "raw_png")
                if not rel or not (ROOT / rel).is_file():
                    continue
                deck = rec.get("deck", "world")
                anchors.append({
                    "id": f"r2super:{iid}",
                    "deck": deck,
                    "source": "superlike",
                    "label": f"★ {rec.get('archetype_id', job_id)} ({variant})",
                    "url": f"/anchor/root/{rel}",
                })
        except Exception:
            pass

    if UPLOADS_DIR.is_dir():
        for f in sorted(UPLOADS_DIR.glob("*.png"), key=lambda p: p.stat().st_mtime, reverse=True):
            anchors.append({
                "id": f"upload:{f.name}",
                "deck": "all",
                "source": "upload",
                "label": f.stem,
                "url": f"/media/uploads/{f.name}",
            })
    return anchors


def resolve_ref_path(ref_id: str) -> Path | None:
    if ref_id.startswith("r1:"):
        _, deck, fname = ref_id.split(":", 2)
        sub = DECK_TO_R1.get(deck, "world")
        p = (ROUND1_DIR / sub / fname).resolve()
        return p if p.is_file() else None
    if ref_id.startswith("r2super:"):
        iid = ref_id.split(":", 1)[1]
        if "__" not in iid:
            return None
        job_id, variant = iid.rsplit("__", 1)
        rec_file = NIGHT_DIR / "receipts" / f"{job_id}.json"
        if not rec_file.is_file():
            return None
        rec = json.loads(rec_file.read_text())
        rel = rec.get("rgb555_png" if variant == "rgb555" else "raw_png")
        p = (ROOT / rel).resolve() if rel else None
        return p if (p and p.is_file()) else None
    if ref_id.startswith("upload:"):
        fname = Path(ref_id.split(":", 1)[1]).name
        p = (UPLOADS_DIR / fname).resolve()
        return p if p.is_file() else None
    if ref_id.startswith("item:"):
        item_id = ref_id.split(":", 1)[1]
        st = load_state()
        it = st["items"].get(item_id)
        if not it:
            return None
        p = (IMAGES_DIR / it["filename"]).resolve()
        return p if p.is_file() else None
    return None


def _part_from_path(path: Path) -> types.Part:
    mime = "image/png" if path.suffix.lower() == ".png" else "image/jpeg"
    return types.Part.from_bytes(data=path.read_bytes(), mime_type=mime)


# Subtle lens / framing micro-jitters so 4-grid tiles feel like Midjourney's 4 distinct takes instead of 4 identical clones
QUAD_VARIATIONS = [
    "Framing pass 1: crisp three-quarter hero composition with strong readable silhouette.",
    "Framing pass 2: slightly wider dynamic angle with bold foreground-to-background depth.",
    "Framing pass 3: alternate angle and distinct color-blocking details on secondary surfaces.",
    "Framing pass 4: bold unexpected silhouette detail and tactile material contrast.",
]


def _generate_single_vertex(
    *,
    slot_idx: int,
    model_name: str,
    prompt_core: str,
    style_tail: str,
    prime_prefix: str,
    custom_instruction: str = "",
    sref_paths: list[Path],
    parent_path: Path | None,
    vary_mode: str | None,
    aspect_ratio: str,
) -> tuple[bytes, str]:
    client = get_vertex_client()
    parts: list = []

    if parent_path and parent_path.is_file():
        parts.append(_part_from_path(parent_path))

    for sp in sref_paths[:4]:
        if sp.is_file():
            parts.append(_part_from_path(sp))

    clean_caption = f"{prompt_core.strip().rstrip('.')}."
    if style_tail.strip():
        clean_caption = f"{clean_caption} {style_tail.strip()}"

    instructions: list[str] = []
    if custom_instruction.strip():
        instructions.append(custom_instruction.strip())
    if prime_prefix.strip():
        instructions.append(prime_prefix.strip())

    if parent_path and vary_mode == "subtle":
        instructions.append(
            "Create a SUBTLE variation of the first attached image: keep the exact same subject, camera angle, lighting, and palette, "
            "but refine the faceted 3D geometry, crisp point-sampled pixel textures, and secondary details. "
            f"(Variation #{slot_idx + 1})"
        )
    elif parent_path and vary_mode == "strong":
        instructions.append(
            "Create a STRONG creative riff on the first attached image: re-imagine the pose, silhouette proportions, camera angle, "
            f"and details while staying in the exact same 3D game world. ({QUAD_VARIATIONS[slot_idx % 4]})"
        )
    elif parent_path and vary_mode == "remix":
        instructions.append(
            "Remix and transform the first attached image according to the new prompt below while keeping its faceted low-poly 3D game aesthetic:"
        )
    elif sref_paths:
        instructions.append(
            "STYLE REFERENCE ONLY: Match the blunt faceted 3D polygon geometry, nearest-neighbor point-sampled pixel textures, "
            "and hard aliased game-render aesthetic of the attached style reference image(s), WITHOUT copying their subjects. "
            f"{QUAD_VARIATIONS[slot_idx % 4]}"
        )
    else:
        instructions.append(QUAD_VARIATIONS[slot_idx % 4])

    instructions.append(clean_caption)
    full_text = "\n\n".join(instructions)
    parts.append(full_text)

    img_cfg = {"aspect_ratio": aspect_ratio}
    if model_name == MODEL_HQ:
        img_cfg["image_size"] = "1K"

    resp = client.models.generate_content(
        model=model_name,
        contents=parts,
        config=types.GenerateContentConfig(
            response_modalities=["IMAGE"],
            temperature=1.0,
            image_config=types.ImageConfig(**img_cfg),
        ),
    )
    for cand in resp.candidates or []:
        if not cand.content:
            continue
        for part in cand.content.parts or []:
            if part.inline_data and part.inline_data.data:
                return part.inline_data.data, clean_caption
    raise RuntimeError(f"{model_name} returned no image (safety/empty response).")


def _generate_batch_fal(
    *,
    count: int,
    deck: str,
    prompt_core: str,
    style_tail: str,
    prime_prefix: str,
    lora_scale: float,
) -> list[tuple[bytes, str, int]]:
    if fal_client is None or not os.environ.get("FAL_KEY"):
        raise RuntimeError("FAL_KEY is not set.")
    receipt_path = DECK_TO_RECEIPT[deck]
    lora_url = json.loads(receipt_path.read_text())["result"]["lora_file"]["url"]
    clean_caption = f"{prompt_core.strip().rstrip('.')}."
    if style_tail.strip():
        clean_caption = f"{clean_caption} {style_tail.strip()}"
    gen_prompt = f"{prime_prefix.strip()} {clean_caption}".strip() if prime_prefix.strip() else clean_caption

    out: list[tuple[bytes, str, int]] = []
    base_seed = random.randint(100000, 9999999)
    for idx in range(count):
        seed = base_seed + idx * 137
        res = fal_client.subscribe(
            "fal-ai/krea-2/turbo/lora",
            arguments={
                "prompt": gen_prompt,
                "loras": [{"path": lora_url, "scale": lora_scale}],
                "image_size": {"width": 1024, "height": 1024},
                "num_inference_steps": 8,
                "guidance_scale": 1.0,
                "seed": seed,
            },
        )
        img_url = res["images"][0]["url"]
        with urllib.request.urlopen(img_url) as r:
            out.append((r.read(), clean_caption, seed))
    return out


def run_imagine(body: dict) -> dict:
    deck = body.get("deck") if body.get("deck") in ("cars", "people", "world") else "world"
    engine = body.get("engine") or "banana_hq"
    count = max(1, min(int(body.get("count", 4)), 4))
    prompt_core = (body.get("prompt") or "").strip()
    if not prompt_core:
        raise ValueError("Type a prompt first!")
    style_tail = body.get("style_tail") if body.get("style_tail") is not None else DEFAULT_STYLE_TAIL
    prime_prefix = (body.get("prime_prefix") or "").strip()
    custom_instruction = (body.get("custom_instruction") or "").strip()
    sref_ids = body.get("sref_ids") or []
    parent_item_id = body.get("parent_item_id")
    vary_mode = body.get("vary_mode")  # None | "subtle" | "strong" | "remix"
    aspect_ratio = body.get("aspect_ratio") or "1:1"
    lora_scale = float(body.get("lora_scale", 0.75))

    sref_paths = [p for rid in sref_ids if (p := resolve_ref_path(rid)) is not None]
    parent_path = resolve_ref_path(f"item:{parent_item_id}") if parent_item_id else None

    batch_id = f"b_{int(time.time())}_{uuid.uuid4().hex[:5]}"
    created_items: list[dict] = []
    errors: list[str] = []
    t0 = time.monotonic()

    if engine == "fal_krea2":
        results = _generate_batch_fal(
            count=count,
            deck=deck,
            prompt_core=prompt_core,
            style_tail=style_tail,
            prime_prefix=prime_prefix,
            lora_scale=lora_scale,
        )
        for idx, (raw_bytes, clean_cap, seed) in enumerate(results):
            item_id = f"{batch_id}_{idx + 1}"
            fname = f"{item_id}.png"
            w, h = normalize_png_1024(raw_bytes, IMAGES_DIR / fname)
            created_items.append({
                "id": item_id,
                "batch_id": batch_id,
                "slot": idx + 1,
                "deck": deck,
                "engine": f"fal:krea2(w={lora_scale})",
                "filename": fname,
                "width": w,
                "height": h,
                "prompt_core": prompt_core,
                "prime_prefix": prime_prefix,
                "caption": clean_cap,
                "seed": seed,
                "vote": "unvoted",
                "sref_ids": sref_ids,
                "parent_item_id": parent_item_id,
                "vary_mode": vary_mode,
                "created_at": int(time.time()),
            })
    else:
        model_name = MODEL_FAST if engine == "banana_fast" else MODEL_HQ
        with concurrent.futures.ThreadPoolExecutor(max_workers=count) as pool:
            futs = {
                pool.submit(
                    _generate_single_vertex,
                    slot_idx=idx,
                    model_name=model_name,
                    prompt_core=prompt_core,
                    style_tail=style_tail,
                    prime_prefix=prime_prefix,
                    custom_instruction=custom_instruction,
                    sref_paths=sref_paths,
                    parent_path=parent_path,
                    vary_mode=vary_mode,
                    aspect_ratio=aspect_ratio,
                ): idx
                for idx in range(count)
            }
            ordered_out: list[tuple[int, bytes, str]] = []
            for fut in concurrent.futures.as_completed(futs):
                idx = futs[fut]
                try:
                    img_bytes, clean_cap = fut.result()
                    ordered_out.append((idx, img_bytes, clean_cap))
                except Exception as exc:  # noqa: BLE001
                    errors.append(f"Tile {idx + 1}: {exc}")
            ordered_out.sort(key=lambda t: t[0])

        if not ordered_out:
            raise RuntimeError("All tiles failed: " + "; ".join(errors))

        for idx, raw_bytes, clean_cap in ordered_out:
            item_id = f"{batch_id}_{idx + 1}"
            fname = f"{item_id}.png"
            w, h = normalize_png_1024(raw_bytes, IMAGES_DIR / fname)
            created_items.append({
                "id": item_id,
                "batch_id": batch_id,
                "slot": idx + 1,
                "deck": deck,
                "engine": model_name,
                "filename": fname,
                "width": w,
                "height": h,
                "prompt_core": prompt_core,
                "prime_prefix": prime_prefix,
                "caption": clean_cap,
                "vote": "unvoted",
                "sref_ids": sref_ids,
                "parent_item_id": parent_item_id,
                "vary_mode": vary_mode,
                "created_at": int(time.time()),
            })

    elapsed = round(time.monotonic() - t0, 2)
    batch_rec = {
        "id": batch_id,
        "deck": deck,
        "engine": engine,
        "prompt_core": prompt_core,
        "prime_prefix": prime_prefix,
        "custom_instruction": custom_instruction,
        "style_tail": style_tail,
        "sref_ids": sref_ids,
        "parent_item_id": parent_item_id,
        "vary_mode": vary_mode,
        "item_ids": [it["id"] for it in created_items],
        "elapsed_sec": elapsed,
        "errors": errors,
        "created_at": int(time.time()),
    }

    with LOCK:
        st = load_state()
        for it in created_items:
            st["items"][it["id"]] = it
        st["batches"].insert(0, batch_rec)
        if engine == "fal_krea2":
            st["stats"]["fal_images"] = st["stats"].get("fal_images", 0) + len(created_items)
        else:
            st["stats"]["gcp_images"] = st["stats"].get("gcp_images", 0) + len(created_items)
            st["stats"]["est_gcp_usd"] = round(st["stats"].get("est_gcp_usd", 0.0) + 0.0336 * len(created_items), 4)
        save_state(st)

    return {"batch": batch_rec, "items": created_items}


def create_crunch_twin(item_id: str, pixel_step: int = 1, crush: float = 6.0, strength: float = 14.0) -> dict:
    """Optional on-demand RGB555 crunch version ONLY when the user explicitly clicks Crunch on a tile they want grittier."""
    with LOCK:
        st = load_state()
        src_item = st["items"].get(item_id)
        if not src_item:
            raise ValueError("Item not found")
        src_path = IMAGES_DIR / src_item["filename"]
        if not src_path.is_file():
            raise ValueError("Image file missing")

        new_id = f"{item_id}_rgb555_{uuid.uuid4().hex[:4]}"
        new_fname = f"{new_id}.png"
        dst_path = IMAGES_DIR / new_fname
        w, h, rgb = read_rgb_png(src_path)
        out_rgb = dither_rgb555(
            w,
            h,
            rgb,
            pixel_step=pixel_step,
            dither_strength=strength,
            grunge_contrast=1.0,
            shadow_crush=crush,
            matrix_size=4,
            bits_per_channel=5,
        )
        write_rgb_png(dst_path, w, h, out_rgb)
        twin = dict(src_item)
        twin.update({
            "id": new_id,
            "filename": new_fname,
            "engine": f"{src_item['engine']}+RGB555",
            "parent_item_id": item_id,
            "vary_mode": "rgb555_crunch",
            "vote": "keep",
            "created_at": int(time.time()),
        })
        st["items"][new_id] = twin
        # Append to parent batch so it shows right next to it
        for b in st["batches"]:
            if b["id"] == src_item["batch_id"]:
                b["item_ids"].append(new_id)
                break
        save_state(st)
        return twin


def export_merged_round2(*, dedupe_arena_pairs: bool = True, reveal: bool = False) -> dict:
    """Merge Round-1 gold + curated Arena Round-2 winners + NEW Riff Studio keeps/superlikes into clean Round-2 zips."""
    from tools.arena_server import scan_items  # reuse Arena reader directly

    arena_items = scan_items()
    arena_chosen = [it for it in arena_items if it["vote"] in ("keep", "superlike")]

    if dedupe_arena_pairs:
        # Keep ONLY Nat's preferred variant per pair_id (superlike > keep; if tied, prefer rgb555 when Nat superliked both or raw otherwise)
        by_pair: dict[str, list[dict]] = {}
        for it in arena_chosen:
            by_pair.setdefault(it["pair_id"], []).append(it)
        deduped_arena: list[dict] = []
        for _, group in by_pair.items():
            if len(group) == 1:
                deduped_arena.append(group[0])
            else:
                group.sort(key=lambda x: (0 if x["vote"] == "superlike" else 1, 0 if x["variant"] == "raw" else 1))
                deduped_arena.append(group[0])
        arena_chosen = deduped_arena

    st = load_state()
    riff_chosen = [
        it for it in st["items"].values()
        if it.get("vote") in ("keep", "superlike") and (IMAGES_DIR / it["filename"]).is_file()
    ]
    riff_chosen.sort(key=lambda x: (0 if x.get("vote") == "superlike" else 1, x.get("created_at", 0)))

    ROUND2_DIR.mkdir(parents=True, exist_ok=True)
    summary: dict[str, dict] = {}

    for deck in ("cars", "people", "world"):
        deck_dir = ROUND2_DIR / deck
        if deck_dir.exists():
            shutil.rmtree(deck_dir)
        deck_dir.mkdir(parents=True, exist_ok=True)

        n_r1 = 0
        n_arena = 0
        n_riff = 0

        r1_sub = ROUND1_DIR / DECK_TO_R1[deck]
        if r1_sub.is_dir():
            for png in sorted(r1_sub.glob("*.png")):
                txt = png.with_suffix(".txt")
                stem = f"r1_{png.stem}"
                shutil.copy2(png, deck_dir / f"{stem}.png")
                cap = txt.read_text().strip() if txt.is_file() else DEFAULT_STYLE_TAIL
                (deck_dir / f"{stem}.txt").write_text(cap + "\n")
                n_r1 += 1

        for idx, it in enumerate([a for a in arena_chosen if a["deck"] == deck], 1):
            src = NIGHT_DIR / it["rel_path"]
            if not src.is_file():
                continue
            stem = f"r2a_{idx:03d}_{it['id']}"
            shutil.copy2(src, deck_dir / f"{stem}.png")
            (deck_dir / f"{stem}.txt").write_text(it["prompt"].strip() + "\n")
            n_arena += 1

        for idx, it in enumerate([r for r in riff_chosen if r.get("deck") == deck], 1):
            src = IMAGES_DIR / it["filename"]
            stem = f"r2fresh_{idx:03d}_{it['id']}"
            shutil.copy2(src, deck_dir / f"{stem}.png")
            (deck_dir / f"{stem}.txt").write_text(it["caption"].strip() + "\n")
            n_riff += 1

        total = n_r1 + n_arena + n_riff
        zip_name = f"kolmogorov-{DECK_TO_TRAIN[deck]}-round2.zip"
        zip_path = ROUND2_DIR / zip_name
        if zip_path.exists():
            zip_path.unlink()
        with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_STORED) as zf:
            for f in sorted(deck_dir.iterdir()):
                if f.is_file():
                    zf.write(f, f.name)

        summary[deck] = {
            "round1_anchors": n_r1,
            "arena_curated": n_arena,
            "fresh_riff_added": n_riff,
            "total_pairs": total,
            "zip": str(zip_path.relative_to(ROOT)),
        }

    manifest_out = {
        "exported_at": int(time.time()),
        "dedupe_arena_pairs": dedupe_arena_pairs,
        "decks": summary,
    }
    (ROUND2_DIR / "round2_manifest.json").write_text(json.dumps(manifest_out, indent=2) + "\n")
    if reveal:
        try:
            subprocess.Popen(["open", str(ROUND2_DIR)])
        except Exception:
            pass
    return manifest_out


class RiffHandler(BaseHTTPRequestHandler):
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

    def _send_file(self, path: Path) -> None:
        if not path.is_file():
            self.send_error(HTTPStatus.NOT_FOUND)
            return
        ctype = mimetypes.guess_type(str(path))[0] or "application/octet-stream"
        data = path.read_bytes()
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "public, max-age=3600")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        p = parsed.path
        if p in ("/", "/index.html"):
            raw = HTML_FILE.read_bytes()
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(raw)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(raw)
            return

        if p == "/api/state":
            st = load_state()
            anchors = list_sref_anchors()
            deck_counts = {"cars": 0, "people": 0, "world": 0}
            for it in st["items"].values():
                if it.get("vote") in ("keep", "superlike") and it.get("deck") in deck_counts:
                    deck_counts[it["deck"]] += 1
            self._send_json({
                "batches": st["batches"][:80],
                "items": st["items"],
                "stats": st["stats"],
                "fresh_kept_by_deck": deck_counts,
                "anchors": anchors,
                "default_style_tail": DEFAULT_STYLE_TAIL,
                "fal_ready": bool(os.environ.get("FAL_KEY")),
            })
            return

        if p.startswith("/media/images/"):
            fname = Path(unquote(p[len("/media/images/") :])).name
            self._send_file(IMAGES_DIR / fname)
            return

        if p.startswith("/media/uploads/"):
            fname = Path(unquote(p[len("/media/uploads/") :])).name
            self._send_file(UPLOADS_DIR / fname)
            return

        if p.startswith("/anchor/r1/"):
            rel = unquote(p[len("/anchor/r1/") :]).lstrip("/")
            cand = (ROUND1_DIR / rel).resolve()
            if not str(cand).startswith(str(ROUND1_DIR.resolve())):
                self.send_error(HTTPStatus.FORBIDDEN)
                return
            self._send_file(cand)
            return

        if p.startswith("/anchor/root/"):
            rel = unquote(p[len("/anchor/root/") :]).lstrip("/")
            cand = (ROOT / rel).resolve()
            if not str(cand).startswith(str(NIGHT_DIR.resolve())):
                self.send_error(HTTPStatus.FORBIDDEN)
                return
            self._send_file(cand)
            return

        self.send_error(HTTPStatus.NOT_FOUND)

    def do_POST(self) -> None:
        parsed = urlparse(self.path)
        p = parsed.path
        length = int(self.headers.get("Content-Length", "0"))
        body = json.loads(self.rfile.read(length).decode("utf-8")) if length > 0 else {}

        try:
            if p == "/api/imagine":
                res = run_imagine(body)
                self._send_json(res)
                return

            if p == "/api/vote":
                iid = body.get("id")
                vote = body.get("vote")
                deck = body.get("deck")
                caption = body.get("caption")
                with LOCK:
                    st = load_state()
                    it = st["items"].get(iid)
                    if not it:
                        self._send_json({"error": "item not found"}, HTTPStatus.NOT_FOUND)
                        return
                    if vote in ("unvoted", "keep", "superlike", "drop"):
                        it["vote"] = vote
                    if deck in ("cars", "people", "world"):
                        it["deck"] = deck
                    if caption is not None:
                        it["caption"] = str(caption).strip()
                    save_state(st)
                self._send_json({"ok": True, "item": it})
                return

            if p == "/api/crunch":
                iid = body.get("id")
                step = int(body.get("pixel_step", 1))
                crush = float(body.get("crush", 0.0))
                twin = create_crunch_twin(iid, pixel_step=step, crush=crush)
                self._send_json({"ok": True, "item": twin})
                return

            if p == "/api/upload-sref":
                b64_url = body.get("data_url") or ""
                deck = body.get("deck") if body.get("deck") in ("cars", "people", "world", "all") else "all"
                name = re.sub(r"[^a-zA-Z0-9_-]+", "_", (body.get("name") or "sref")).strip("_")[:32] or "sref"
                if "," not in b64_url:
                    raise ValueError("Invalid data_url")
                raw = base64.b64decode(b64_url.split(",", 1)[1])
                fname = f"{name}_{uuid.uuid4().hex[:6]}.png"
                normalize_png_1024(raw, UPLOADS_DIR / fname)
                # Also allow importing straight into Round-2 deck if direct_import=True
                if body.get("direct_import") and deck in ("cars", "people", "world"):
                    cap = (body.get("caption") or f"{name}. {DEFAULT_STYLE_TAIL}").strip()
                    item_id = f"imp_{uuid.uuid4().hex[:8]}"
                    img_fname = f"{item_id}.png"
                    shutil.copy2(UPLOADS_DIR / fname, IMAGES_DIR / img_fname)
                    with LOCK:
                        st = load_state()
                        it = {
                            "id": item_id,
                            "batch_id": "imported",
                            "slot": 1,
                            "deck": deck,
                            "engine": "upload_1024",
                            "filename": img_fname,
                            "width": 1024,
                            "height": 1024,
                            "prompt_core": name,
                            "prime_prefix": "",
                            "caption": cap,
                            "vote": "superlike",
                            "sref_ids": [],
                            "created_at": int(time.time()),
                        }
                        st["items"][item_id] = it
                        b = next((x for x in st["batches"] if x["id"] == "imported"), None)
                        if not b:
                            b = {"id": "imported", "deck": deck, "engine": "upload", "prompt_core": "Dropped / Imported Images", "item_ids": [], "created_at": int(time.time())}
                            st["batches"].insert(0, b)
                        b["item_ids"].insert(0, item_id)
                        save_state(st)
                self._send_json({"ok": True, "anchor_id": f"upload:{fname}", "anchors": list_sref_anchors()})
                return

            if p == "/api/export-round2":
                dedupe = bool(body.get("dedupe_arena_pairs", True))
                reveal = bool(body.get("reveal", True))
                res = export_merged_round2(dedupe_arena_pairs=dedupe, reveal=reveal)
                self._send_json(res)
                return

            self.send_error(HTTPStatus.NOT_FOUND)
        except Exception as exc:  # noqa: BLE001
            self._send_json({"error": str(exc)}, status=HTTPStatus.INTERNAL_SERVER_ERROR)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8795)
    args = parser.parse_args(argv)
    ensure_dirs()
    srv = ThreadingHTTPServer((args.host, args.port), RiffHandler)
    print(f"Kolmogorov Riff Studio -> http://{args.host}:{args.port}", flush=True)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
