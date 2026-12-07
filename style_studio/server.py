"""CubicWave Style Studio — Style Deck + Push-a-Button C12 Tileset Agent.

Routes 100% of Gemini & Nano Banana calls through Google Cloud Vertex AI (ADC)
so usage bills directly to GCP project credits.

Run:
    uv run --with "google-genai>=3.5.0" python style_studio/server.py
"""

from __future__ import annotations

import base64
import json
import os
import random
import re
import subprocess
import threading
import time
import uuid
import zipfile
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

# Route exclusively via Vertex AI Application Default Credentials
os.environ.pop("GEMINI_API_KEY", None)
os.environ.pop("GOOGLE_API_KEY", None)

from google import genai  # noqa: E402
from google.genai import types  # noqa: E402

try:
    import fal_client  # noqa: E402
except ImportError:
    fal_client = None

ROOT = Path(__file__).resolve().parent.parent
STUDIO_DIR = Path(__file__).resolve().parent
DATA_DIR = STUDIO_DIR / "data"
IMG_DIR = DATA_DIR / "images"
LORA_DIR = DATA_DIR / "loras"
MESH_DIR = DATA_DIR / "meshes"
DATA_DIR.mkdir(parents=True, exist_ok=True)
IMG_DIR.mkdir(parents=True, exist_ok=True)
LORA_DIR.mkdir(parents=True, exist_ok=True)
MESH_DIR.mkdir(parents=True, exist_ok=True)

# Load FAL_KEY from style_studio/.env while preserving Vertex AI ADC routing
_ENV_FILE = STUDIO_DIR / ".env"
if _ENV_FILE.exists():
    for _line in _ENV_FILE.read_text().splitlines():
        _line = _line.strip()
        if not _line or _line.startswith("#") or "=" not in _line:
            continue
        _k, _v = _line.split("=", 1)
        _k, _v = _k.strip(), _v.strip().strip('"').strip("'")
        if _k == "FAL_KEY" and _v:
            os.environ["FAL_KEY"] = _v

CARDS_FILE = DATA_DIR / "cards.json"
BIBLE_FILE = DATA_DIR / "bible.json"
JOBS_FILE = DATA_DIR / "jobs.json"
LORAS_FILE = DATA_DIR / "loras.json"
STATS_FILE = DATA_DIR / "stats.json"

PROJECT_ID = os.environ.get("VERTEX_PROJECT", "gen-lang-client-0792354516")
LOCATION = os.environ.get("VERTEX_LOCATION", "global")
TEXT_MODEL = os.environ.get("VERTEX_TEXT_MODEL", "gemini-4-hydrogen")
IMAGE_MODEL_FAST = os.environ.get("VERTEX_IMAGE_MODEL", "gemini-3.1-flash-lite-image")
IMAGE_MODEL_HQ = "gemini-nano-banana-2.1"

SAND3D_PYTHON = ROOT / ".venv-sand3d" / "bin" / "python"
PROGRAMS_DIR = ROOT / "sand3d" / "programs"
QUEUE_FILE = ROOT / "sand3d" / "queue.json"
PREVIEW_DIR = ROOT / "preview"

PORT = int(os.environ.get("STYLE_STUDIO_PORT", "8787"))

STYLE_DECK = [
    ("iPear & Jewelry Strip Mall", "Daylight urban strip mall corner with an iPear Computer Store and Jewelry Store, concrete sidewalk, glass display windows, parked 1990s sedan, distant city skyline"),
    ("Gas Station & Convenience", "Standalone urban gas station canopy with fuel pumps, convenience store entrance, ice chest, asphalt forecourt, utility poles, bright daylight"),
    ("Standalone Fast Food", "Standalone drive-thru fast food restaurant with menu board, striped awning, concrete parking lot, trash bin, parked beater car, daylight"),
    ("Police & Fire Station", "City police precinct beside a red-brick fire station bay with open garage doors, parked boxy 1990s police cruiser and firetruck, concrete apron, daylight"),
    ("Hospital & Ambulance Hall", "Civic hospital entrance with ambulance bay overhang, boxy 1990s ambulance, concrete ramp, glass double doors, chainlink perimeter, daylight"),
    ("Jail & Barbed-Wire Yard", "Concrete municipal jail building behind a tall chainlink fence topped with razor barbed wire, guard booth, cracked asphalt yard, watchtower, daylight"),
    ("School & Apartment Block", "Brick public school next to a mid-rise urban apartment building with fire escapes, chainlink basketball court, sidewalk benches, daylight"),
    ("Fridge & Grocery Food Pack", "Open convenience store glass fridge and shelf stocked with everyday food items: milk cartons, soda cans, cereal boxes, wrapped sandwiches, fruit crates"),
    ("Street Junk & Alley Props", "Urban sidewalk curb with metal trash can, stacked and crumpled newspapers, cardboard boxes, crushed soda cans, storm drain grate, manhole cover, barbed-wire chainlink fence"),
    ("90s Sedans & Beater Cars", "Row of boxy 1990s everyday vehicles parked on cracked urban asphalt: silver sedan, faded hatchback beater, delivery box truck, municipal pickup"),
]

PIECE_SPECS = {
    "wall": {
        "suffix": "wall_3x3",
        "dims_mm": [3000, 260, 3000],
        "joints": [],
        "doorframe": False,
        "tri_budget": 1200,
        "desc": "3000mm wide x 260mm deep x 3000mm tall solid architectural wall bay with stylized relief trim, plinth, cornice, and recessed detail.",
    },
    "window": {
        "suffix": "window_3x3",
        "dims_mm": [3000, 260, 3000],
        "joints": [],
        "doorframe": False,
        "tri_budget": 1600,
        "desc": "3000mm wide x 260mm deep x 3000mm tall modular window wall bay with framed window opening, mullions, sill, and recessed glass pane.",
    },
    "door": {
        "suffix": "door_3x3",
        "dims_mm": [3000, 260, 3000],
        "joints": ["leaf_hinge"],
        "doorframe": True,
        "tri_budget": 1800,
        "desc": "3000mm wide x 260mm deep x 3000mm tall hinged doorway bay (900x2100mm opening) with separate left/right/lintel frame parts and a hinged door leaf with s3d.joint('leaf_hinge', door, on=s3d.bbox(left, '+X-Z'), axis='Z', range=(0, 90)).",
    },
    "facade": {
        "suffix": "facade_3x3",
        "dims_mm": [3000, 340, 3000],
        "joints": [],
        "doorframe": False,
        "tri_budget": 2000,
        "desc": "3000mm wide x 340mm deep x 3000mm tall hero street-facing facade module with pilasters, awning/canopy or stepped crown, signage/accent bars, and rich silhouette.",
    },
}

LOCK = threading.Lock()
_CLIENT: genai.Client | None = None


def get_client() -> genai.Client:
    global _CLIENT
    if _CLIENT is None:
        _CLIENT = genai.Client(vertexai=True, project=PROJECT_ID, location=LOCATION)
    return _CLIENT


def _load_json(path: Path, default):
    if not path.exists():
        return default
    try:
        return json.loads(path.read_text())
    except Exception:
        return default


def _save_json(path: Path, data):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=2))
    tmp.replace(path)


def bump_stat(key: str, inc: float = 1.0):
    with LOCK:
        stats = _load_json(STATS_FILE, {"images": 0, "text_calls": 0, "est_usd": 0.0})
        stats[key] = stats.get(key, 0) + inc
        if key == "images":
            stats["est_usd"] = round(stats.get("est_usd", 0.0) + 0.025 * inc, 4)
        elif key == "text_calls":
            stats["est_usd"] = round(stats.get("est_usd", 0.0) + 0.002 * inc, 4)
        _save_json(STATS_FILE, stats)


def _image_part(path: Path) -> types.Part:
    mime = "image/png" if path.suffix.lower() == ".png" else "image/jpeg"
    return types.Part.from_bytes(data=path.read_bytes(), mime_type=mime)


def extract_style_bible(liked_cards: list[dict]) -> dict:
    if not liked_cards:
        raise ValueError("Like at least 1 style card first!")
    client = get_client()
    parts: list = []
    # Prioritize superlikes, up to 6 reference images
    ordered = sorted(liked_cards, key=lambda c: 0 if c.get("status") == "superlike" else 1)[:6]
    for c in ordered:
        p = IMG_DIR / c["image"]
        if p.exists():
            parts.append(_image_part(p))

    names = ", ".join(c["name"] for c in ordered)
    parts.append(
        f"You are an expert 3D game art director for a modular 3.0m architectural kit (sand3d + Three.js). "
        f"Analyze these liked reference style tiles ({names}) and distill ONE cohesive, actionable Style Bible as strict JSON "
        f"with EXACTLY these keys:\n"
        f"{{\n"
        f'  "style_name": "short evocative 2-4 word title",\n'
        f'  "prefix": "short_snake_case_id_max_10_chars",\n'
        f'  "summary": "2-sentence description of the unified aesthetic",\n'
        f'  "palette_hex": ["#hex1", "#hex2", "#hex3", "#hex4", "#hex5"],\n'
        f'  "sand3d_materials": [\n'
        f'    {{"role": "primary_wall", "kind": "plastic|metal|wood|stone|glass", "hex": "#......", "emission": 0.0}},\n'
        f'    {{"role": "trim_pier", "kind": "plastic|metal|wood|stone|glass", "hex": "#......", "emission": 0.0}},\n'
        f'    {{"role": "accent", "kind": "plastic|metal|wood|stone|glass", "hex": "#......", "emission": 0.0}},\n'
        f'    {{"role": "glow_or_glass", "kind": "plastic|metal|wood|stone|glass", "hex": "#......", "emission": 0.8}}\n'
        f"  ],\n"
        f'  "silhouette_rules": ["rule 1", "rule 2", "rule 3"],\n'
        f'  "trim_grammar": "how plinths, piers, cornices, recesses, and bevels should be proportioned in mm",\n'
        f'  "lora_trigger_word": "c12_..._style"\n'
        f"}}\n"
        f"Output strictly raw JSON matching the schema above."
    )
    resp = client.models.generate_content(
        model=TEXT_MODEL,
        contents=parts,
        config=types.GenerateContentConfig(response_mime_type="application/json"),
    )
    bump_stat("text_calls", 1)
    bible = json.loads(resp.text)
    bible["source_card_ids"] = [c["id"] for c in ordered]
    bible["updated_at"] = int(time.time())
    with LOCK:
        _save_json(BIBLE_FILE, bible)
    return bible


def _read_example_program(name: str) -> str:
    p = PROGRAMS_DIR / f"{name}.py"
    return p.read_text() if p.exists() else ""


def _strip_code_fences(text: str) -> str:
    m = re.search(r"```(?:python)?\s*\n(.*?)```", text, re.DOTALL)
    return m.group(1).strip() if m else text.strip()


def _upsert_queue_entry(entry: dict):
    with LOCK:
        queue = _load_json(QUEUE_FILE, [])
        queue = [e for e in queue if e.get("id") != entry["id"]]
        queue.append(entry)
        _save_json(QUEUE_FILE, queue)


def _update_job(job_id: str, patch: dict):
    with LOCK:
        jobs = _load_json(JOBS_FILE, [])
        for j in jobs:
            if j["id"] == job_id:
                j.update(patch)
                break
        _save_json(JOBS_FILE, jobs)


def _append_job_log(job_id: str, msg: str):
    with LOCK:
        jobs = _load_json(JOBS_FILE, [])
        for j in jobs:
            if j["id"] == job_id:
                j.setdefault("logs", []).append(f"[{time.strftime('%H:%M:%S')}] {msg}")
                break
        _save_json(JOBS_FILE, jobs)


def run_tileset_agent_job(job_id: str, prefix: str, theme_text: str, piece_keys: list[str], bible: dict | None):
    try:
        client = get_client()
        ex_facade = _read_example_program("facade_deco")
        ex_door = _read_example_program("door_hinged_single")

        bible_block = json.dumps(bible, indent=2) if bible else "{}"
        results = []

        for key in piece_keys:
            spec = PIECE_SPECS[key]
            piece_id = f"{prefix}_{spec['suffix']}"
            out_glb = f"{piece_id}.glb"
            dims = spec["dims_mm"]
            prog_path = PROGRAMS_DIR / f"{piece_id}.py"

            _append_job_log(job_id, f"Authoring {piece_id} ({dims[0]}x{dims[1]}x{dims[2]} mm)...")

            system_rules = (
                "You are an expert procedural 3D geometry engineer writing Python programs for Sandflow `sand3d` (Apache-2.0 over bpy).\n"
                "AFFIRMATIVE AUTHORING RULES:\n"
                "1. Define `def build():` returning `s3d.assembly('<piece_id>', ...)`.\n"
                "2. Author all dimensions in MILLIMETRES so the outer bounding box of the returned assembly matches target dims_mm "
                f"within 0.5 mm: X={dims[0]}, Y={dims[1]}, Z={dims[2]} (sorted extents match {sorted(dims)}).\n"
                "3. Seat the floor base at Z=0 (`at(z=0)` sets the part's BASE to z=0; `at(x=...)` sets the center X).\n"
                "4. After any `s3d.join(a, b)`, re-seat the result with `s3d.at(part, z=0)` or an explicit `anchor`.\n"
                "5. Assign `s3d.material(part, kind, hex_color)` (with optional `emission=1.0`) directly on each primitive part at creation.\n"
                "   Valid material kinds: 'plastic', 'metal', 'wood', 'stone', 'glass'.\n"
                "6. Give every part a distinct, clean snake_case identifier.\n"
                "7. Place all sub-parts cleanly inside X in [-dims[0]/2, +dims[0]/2], Y in [-dims[1]/2, +dims[1]/2], Z in [0, dims[2]].\n"
                "   Include two full-height side piers or a backing frame spanning the exact outer envelope so extents hit target mm.\n"
                "8. Import solely `import sand3d as s3d` and stdlib `math`.\n"
                "9. Output pure executable Python source code.\n\n"
                f"EXAMPLE 1 (facade_deco.py):\n```python\n{ex_facade}\n```\n\n"
                f"EXAMPLE 2 (door_hinged_single.py):\n```python\n{ex_door}\n```\n"
            )

            user_prompt = (
                f"Create `sand3d/programs/{piece_id}.py`.\n"
                f"Piece spec: {spec['desc']}\n"
                f"Exact target dims_mm (X, Y, Z): {dims}\n"
                f"Required joints: {spec['joints']}\n"
                f"Theme / demand: {theme_text}\n"
                f"Style Bible:\n{bible_block}\n"
                "Make it visually distinctive, stylized, and architecturally rich while staying well under the triangle budget."
            )

            code = ""
            passed = False
            last_err = ""

            for attempt in range(1, 4):
                if attempt == 1:
                    prompt = system_rules + "\n\n" + user_prompt
                else:
                    _append_job_log(job_id, f"Self-healing {piece_id} (attempt {attempt}/3)...")
                    prompt = (
                        system_rules
                        + "\n\nThe previous code failed `sand3d/build_and_check.py`. Fix it completely.\n"
                        + f"TARGET dims_mm: {dims}, joints: {spec['joints']}\n"
                        + f"PREVIOUS CODE:\n```python\n{code}\n```\n"
                        + f"VALIDATOR ERROR:\n{last_err}\n"
                        + "Return ONLY the fixed Python code."
                    )

                resp = client.models.generate_content(model=TEXT_MODEL, contents=prompt)
                bump_stat("text_calls", 1)
                code = _strip_code_fences(resp.text or "")
                prog_path.write_text(code + "\n")

                queue_entry = {
                    "id": piece_id,
                    "family": f"style_{prefix}",
                    "out": out_glb,
                    "dims_mm": dims,
                    "joints": spec["joints"],
                    "doorframe": spec["doorframe"],
                    "tri_budget": spec["tri_budget"],
                }
                _upsert_queue_entry(queue_entry)

                _append_job_log(job_id, f"Compiling & Khronos-validating {piece_id} (attempt {attempt})...")
                proc = subprocess.run(
                    [str(SAND3D_PYTHON), str(ROOT / "sand3d" / "build_and_check.py"), "--only", piece_id],
                    cwd=str(ROOT),
                    capture_output=True,
                    text=True,
                    timeout=180,
                )
                combined = (proc.stdout + "\n" + proc.stderr).strip()
                if proc.returncode == 0:
                    passed = True
                    _append_job_log(job_id, f"PASS: {piece_id} -> out_sand3d/{out_glb} (Khronos VALID!)")
                    break
                else:
                    last_err = combined[-1800:]
                    _append_job_log(job_id, f"Check failed ({piece_id}): {last_err.splitlines()[-1] if last_err else 'error'}")

            preview_name = None
            if passed:
                _append_job_log(job_id, f"Rendering preview PNG for {piece_id}...")
                rproc = subprocess.run(
                    [str(SAND3D_PYTHON), str(ROOT / "sand3d" / "render_previews.py"), piece_id],
                    cwd=str(ROOT),
                    capture_output=True,
                    text=True,
                    timeout=120,
                )
                if rproc.returncode == 0 and (PREVIEW_DIR / f"s3d_{piece_id}.png").exists():
                    preview_name = f"s3d_{piece_id}.png"
                    _append_job_log(job_id, f"Preview ready: preview/{preview_name}")

            results.append({
                "id": piece_id,
                "out": f"out_sand3d/{out_glb}",
                "program": f"sand3d/programs/{piece_id}.py",
                "passed": passed,
                "preview": preview_name,
                "error": "" if passed else last_err[-400:],
            })
            _update_job(job_id, {"results": results})

        all_ok = all(r["passed"] for r in results)
        _update_job(job_id, {"status": "done" if all_ok else "partial", "finished_at": int(time.time())})
        _append_job_log(job_id, "Job complete!" if all_ok else "Job finished with some pieces needing attention.")
    except Exception as e:
        _append_job_log(job_id, f"FATAL: {e}")
        _update_job(job_id, {"status": "failed", "error": str(e), "finished_at": int(time.time())})


def _update_lora(lora_id: str, patch: dict):
    with LOCK:
        loras = _load_json(LORAS_FILE, [])
        for l in loras:
            if l["id"] == lora_id:
                l.update(patch)
                break
        _save_json(LORAS_FILE, loras)


def _append_lora_log(lora_id: str, msg: str):
    with LOCK:
        loras = _load_json(LORAS_FILE, [])
        for l in loras:
            if l["id"] == lora_id:
                l.setdefault("logs", []).append(f"[{time.strftime('%H:%M:%S')}] {msg}")
                break
        _save_json(LORAS_FILE, loras)


VALID_DECKS = ("world", "cars", "people")
CAPTION_CACHE_FILE = LORA_DIR / "caption_cache.json"

LORA_TRAINERS: dict[str, dict] = {
    "flux3_klein": {
        "id": "flux3_klein",
        "label": "FLUX.3 Klein",
        "train_endpoint": "blackforestlabs/flux-3/klein/base/trainer",
        "infer_endpoint": "blackforestlabs/flux-3/klein/text-to-image/lora",
        "cost_per_step": 0.0043,
        "step_multiple": 1,
        "draw_things": False,
    },
    "flux2_klein_9b": {
        "id": "flux2_klein_9b",
        "label": "FLUX.2 Klein 9B",
        "train_endpoint": "fal-ai/flux-2-klein-9b-base-trainer",
        "infer_endpoint": "fal-ai/flux-2/klein/9b/base/lora",
        "cost_per_step": 0.0043,
        "step_multiple": 100,
        "draw_things": True,
    },
    "flux2_dev": {
        "id": "flux2_dev",
        "label": "FLUX.2 Dev",
        "train_endpoint": "fal-ai/flux-2-trainer-v2",
        "infer_endpoint": "fal-ai/flux-2/lora",
        "cost_per_step": 0.0064,
        "step_multiple": 100,
        "draw_things": False,
    },
    "flux1_dev": {
        "id": "flux1_dev",
        "label": "FLUX.1 Dev (Legacy)",
        "train_endpoint": "fal-ai/flux-lora-fast-training",
        "infer_endpoint": "fal-ai/flux-lora",
        "cost_per_step": 0.0200,
        "step_multiple": 1,
        "draw_things": True,
    },
}
DEFAULT_TRAINER = "flux2_klein_9b"


def _lora_arch(rec: dict) -> str:
    arch = rec.get("arch") or "flux1_dev"
    return arch if arch in LORA_TRAINERS else "flux1_dev"


def _lora_infer_endpoint(rec: dict) -> str:
    if rec.get("infer_endpoint"):
        return rec["infer_endpoint"]
    return LORA_TRAINERS[_lora_arch(rec)]["infer_endpoint"]


def _load_caption_cache() -> dict[str, str]:
    cache: dict[str, str] = _load_json(CAPTION_CACHE_FILE, {})
    if not cache:
        # Seed from any previously generated *_captions.json files on disk
        for f in sorted(LORA_DIR.glob("*_captions.json")):
            try:
                raw = json.loads(f.read_text())
                for stem, full_cap in raw.items():
                    parts = stem.split("_", 1)
                    cid = parts[1] if len(parts) == 2 and parts[0].isdigit() else stem
                    base = re.sub(r",\s*in the style of\s+[A-Za-z0-9_-]+\s*$", "", full_cap).strip()
                    if cid and base:
                        cache[cid] = base
            except Exception:
                pass
        if cache:
            _save_json(CAPTION_CACHE_FILE, cache)
    return cache


def _normalize_deck(val: str | None) -> str:
    v = (val or "world").strip().lower()
    return v if v in VALID_DECKS else "world"


def _caption_for_style_lora(img_path: Path, trigger_word: str, deck: str = "world", card_id: str | None = None) -> str:
    """Caption concrete physical objects, spatial layout, and camera framing so the LoRA binds visual style to trigger_word."""
    if card_id:
        with LOCK:
            cache = _load_caption_cache()
            cached_base = cache.get(card_id)
        if cached_base:
            return f"{cached_base}, in the style of {trigger_word}"

    deck_hint = {
        "world": (
            "Write 1 concise factual sentence naming the physical buildings, street layout, landscape, props, and camera angle visible here "
            "(e.g. 'corner bodega and bookshop beside a glass bus shelter, bench, and wire trash can on an asphalt street'). "
        ),
        "cars": (
            "Write 1 concise factual sentence naming the vehicle body type, paint color, trim, open windows, interior seats and steering wheel, wheels, ground surface, and camera angle visible here "
            "(e.g. 'maroon four-door station wagon with open side windows on a plain grey floor, three-quarter front-left view'). "
        ),
        "people": (
            "Write 1 concise factual sentence naming the person's build, clothing, hairstyle, accessories, pose, ground surface, and camera angle visible here "
            "(e.g. 'adult pedestrian in an oversized olive windbreaker, baggy jeans, and sneakers standing in a relaxed A-pose on a plain grey floor, front three-quarter view'). "
        ),
    }.get(_normalize_deck(deck), "")
    fallback_subj = {"world": "urban street scene", "cars": "parked vehicle", "people": "full-body character"}.get(_normalize_deck(deck), "scene")
    try:
        client = get_client()
        resp = client.models.generate_content(
            model=TEXT_MODEL,
            contents=[
                _image_part(img_path),
                deck_hint + "Keep every word grounded in literal physical nouns, spatial arrangement, and camera viewpoint.",
            ],
        )
        bump_stat("text_calls", 1)
        desc = (resp.text or fallback_subj).strip().rstrip(".")
        if card_id and desc:
            with LOCK:
                cache = _load_caption_cache()
                cache[card_id] = desc
                _save_json(CAPTION_CACHE_FILE, cache)
        return f"{desc}, in the style of {trigger_word}"
    except Exception:
        return f"{fallback_subj}, in the style of {trigger_word}"


def run_fal_lora_job(
    lora_id: str,
    trigger_word: str,
    steps: int,
    liked_cards: list[dict],
    deck: str = "world",
    arch: str = DEFAULT_TRAINER,
):
    try:
        if fal_client is None or not os.environ.get("FAL_KEY"):
            raise RuntimeError("fal-client or FAL_KEY missing.")

        spec = LORA_TRAINERS.get(arch) or LORA_TRAINERS[DEFAULT_TRAINER]
        train_ep = spec["train_endpoint"]

        _append_lora_log(lora_id, f"Preparing {len(liked_cards)} {deck} images & captions...")
        zip_path = LORA_DIR / f"{lora_id}_dataset.zip"
        captions_map: dict[str, str] = {}
        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
            for i, c in enumerate(liked_cards):
                img_p = IMG_DIR / c["image"]
                if not img_p.exists():
                    continue
                stem = f"{i+1:02d}_{c['id']}"
                zf.write(img_p, f"{stem}{img_p.suffix}")
                cap = _caption_for_style_lora(img_p, trigger_word, c.get("deck") or deck, card_id=c["id"])
                captions_map[stem] = cap
                zf.writestr(f"{stem}.txt", cap)
        (LORA_DIR / f"{lora_id}_captions.json").write_text(json.dumps(captions_map, indent=2))

        _append_lora_log(lora_id, "Uploading dataset zip to fal.ai storage...")
        data_url = fal_client.upload_file(str(zip_path))

        est_cost = round(steps * spec["cost_per_step"], 2)
        _append_lora_log(lora_id, f"Submitting {train_ep} (steps={steps}, est=${est_cost:.2f})...")

        if arch == "flux3_klein":
            train_args = {
                "images_data_url": data_url,
                "trigger_phrase": f"in the style of {trigger_word}",
                "steps": steps,
            }
        elif arch in ("flux2_klein_9b", "flux2_dev"):
            train_args = {
                "image_data_url": data_url,
                "default_caption": f"in the style of {trigger_word}",
                "steps": steps,
            }
        else:
            train_args = {
                "images_data_url": data_url,
                "trigger_word": trigger_word,
                "is_style": True,
                "steps": steps,
            }

        handler = fal_client.submit(train_ep, arguments=train_args)
        _update_lora(lora_id, {"request_id": handler.request_id})
        _append_lora_log(lora_id, f"Queued on fal.ai (request_id={handler.request_id}). Waiting for completion...")

        result = handler.get()
        lora_file = (result or {}).get("diffusers_lora_file") or (result or {}).get("lora_file") or {}
        lora_url = lora_file.get("url")
        if not lora_url:
            raise RuntimeError(f"Training completed without LoRA file URL: {result}")

        # Download .safetensors locally for free M1 Pro inference later
        local_name = f"{trigger_word}_{arch}_{lora_id}.safetensors"
        local_path = LORA_DIR / local_name
        try:
            import urllib.request
            urllib.request.urlretrieve(lora_url, str(local_path))
            _append_lora_log(lora_id, f"Downloaded weights -> style_studio/data/loras/{local_name}")
        except Exception as dl_err:
            local_name = ""
            _append_lora_log(lora_id, f"Note: remote LoRA URL ready (local download skipped: {dl_err})")

        _update_lora(lora_id, {
            "status": "done",
            "lora_url": lora_url,
            "local_file": local_name,
            "finished_at": int(time.time()),
        })
        _append_lora_log(lora_id, f"DONE! {spec['label']} LoRA '{trigger_word}' ready.")
    except Exception as e:
        _append_lora_log(lora_id, f"ERROR: {e}")
        _update_lora(lora_id, {"status": "failed", "error": str(e), "finished_at": int(time.time())})


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        pass  # Keep terminal clean

    def _send_json(self, obj, code=HTTPStatus.OK):
        raw = json.dumps(obj).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def _send_file(self, path: Path, content_type: str):
        if not path.exists() or not path.is_file():
            self.send_error(HTTPStatus.NOT_FOUND)
            return
        raw = path.read_bytes()
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def _read_body(self) -> dict:
        n = int(self.headers.get("Content-Length", "0"))
        if n <= 0:
            return {}
        return json.loads(self.rfile.read(n).decode("utf-8"))

    def do_GET(self):
        parsed = urlparse(self.path)
        p = parsed.path
        if p == "/" or p == "/index.html":
            return self._send_file(STUDIO_DIR / "index.html", "text/html; charset=utf-8")
        if p.startswith("/img/"):
            name = Path(p[5:]).name
            ct = "image/png" if name.endswith(".png") else "image/jpeg"
            return self._send_file(IMG_DIR / name, ct)
        if p.startswith("/preview/"):
            name = Path(p[9:]).name
            return self._send_file(PREVIEW_DIR / name, "image/png")
        if p.startswith("/loras/"):
            name = Path(p[7:]).name
            if not name.endswith(".safetensors"):
                self.send_error(HTTPStatus.FORBIDDEN)
                return
            return self._send_file(LORA_DIR / name, "application/octet-stream")
        if p.startswith("/meshes/"):
            name = Path(p[8:]).name
            if not name.endswith(".glb"):
                self.send_error(HTTPStatus.FORBIDDEN)
                return
            return self._send_file(MESH_DIR / name, "model/gltf-binary")
        if p == "/api/state":
            cards = _load_json(CARDS_FILE, [])
            bible = _load_json(BIBLE_FILE, None)
            jobs = _load_json(JOBS_FILE, [])
            loras = _load_json(LORAS_FILE, [])
            for l in loras:
                arch = _lora_arch(l)
                l.setdefault("arch", arch)
                l.setdefault("arch_label", LORA_TRAINERS[arch]["label"])
            stats = _load_json(STATS_FILE, {"images": 0, "text_calls": 0, "est_usd": 0.0})
            return self._send_json({
                "project": PROJECT_ID,
                "location": LOCATION,
                "text_model": TEXT_MODEL,
                "image_model": IMAGE_MODEL_FAST,
                "fal_ready": bool(fal_client is not None and os.environ.get("FAL_KEY")),
                "trainers": list(LORA_TRAINERS.values()),
                "default_trainer": DEFAULT_TRAINER,
                "cards": cards,
                "bible": bible,
                "jobs": jobs[:15],
                "loras": loras[:20],
                "stats": stats,
                "presets": [n for n, _ in STYLE_DECK],
            })
        if p == "/api/export-lora-zip":
            qs = parse_qs(parsed.query)
            deck = qs.get("deck", [None])[0]
            trig_q = qs.get("trigger", [None])[0]
            cards = _load_json(CARDS_FILE, [])
            liked = [c for c in cards if c.get("status") in ("like", "superlike")]
            if deck in VALID_DECKS:
                liked = [c for c in liked if _normalize_deck(c.get("deck")) == deck]
            if not liked:
                return self._send_json({"error": "Like at least 1 style card in this deck first."}, HTTPStatus.BAD_REQUEST)
            bible = _load_json(BIBLE_FILE, {}) or {}
            trigger = trig_q or bible.get("lora_trigger_word", f"kolmo_{deck or 'world'}")
            zip_path = LORA_DIR / f"exported_{trigger}_dataset.zip"
            with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
                for i, c in enumerate(liked):
                    img_p = IMG_DIR / c["image"]
                    if not img_p.exists():
                        continue
                    stem = f"{i+1:02d}_{c['id']}"
                    zf.write(img_p, f"{stem}{img_p.suffix}")
                    caption = _caption_for_style_lora(img_p, trigger, c.get("deck") or deck or "world", card_id=c["id"])
                    zf.writestr(f"{stem}.txt", caption)
            return self._send_file(zip_path, "application/zip")
        self.send_error(HTTPStatus.NOT_FOUND)

    def do_POST(self):
        parsed = urlparse(self.path)
        p = parsed.path
        try:
            body = self._read_body()
            if p == "/api/purge-rejected":
                with LOCK:
                    cards = _load_json(CARDS_FILE, [])
                    loras = _load_json(LORAS_FILE, [])
                    kept = [c for c in cards if c.get("status") != "nope"]
                    removed = len(cards) - len(kept)
                    _save_json(CARDS_FILE, kept)
                    used = {c["image"] for c in kept}
                    for l in loras:
                        for s in l.get("samples", []):
                            used.add(s["image"])
                    files_deleted = 0
                    for f in IMG_DIR.iterdir():
                        if f.is_file() and f.name not in used:
                            f.unlink(missing_ok=True)
                            files_deleted += 1
                return self._send_json({"removed_cards": removed, "deleted_files": files_deleted})

            if p == "/api/whisk":
                subject = (body.get("subject") or "").strip()
                scene = (body.get("scene") or "").strip()
                deck = _normalize_deck(body.get("deck"))
                tripo_isolated = bool(body.get("tripo_isolated", False))
                count = max(1, min(int(body.get("count", 1)), 12))
                engine = body.get("engine") or "vertex_hq"
                aspect_ratio = body.get("aspect_ratio") or "4:3"
                image_size = body.get("image_size") or "2K"
                style_ids = body.get("style_ids") or []
                subject_b64 = body.get("subject_b64")
                scene_b64 = body.get("scene_b64")

                desc_bits = []
                if subject:
                    desc_bits.append(f"{subject}.")
                if tripo_isolated:
                    if deck == "people":
                        desc_bits.append(
                            "Single full-body character head-to-toe standing in a clean relaxed A-pose on a plain neutral grey floor, arms slightly away from torso, separated fingers and clear footwear, three-quarter front view."
                        )
                    elif deck == "world":
                        desc_bits.append(
                            "Single standalone modular building or street prop centered in three-quarter front view on a plain neutral grey ground plane, crisp silhouette, unobstructed base."
                        )
                    else:
                        desc_bits.append(
                            "Single vehicle centered in three-quarter front-left view on a plain neutral grey floor, side windows rolled all the way down into the doors, crystal-clear transparent windshield showing the seats, steering wheel, and dashboard inside, all four wheels straight."
                        )
                elif scene:
                    desc_bits.append(f"{scene}.")
                elif not desc_bits:
                    desc_bits.append(
                        "Full-body everyday urban pedestrian on sidewalk." if deck == "people"
                        else ("Parked 1990s everyday car on cracked asphalt." if deck == "cars" else "Urban street corner in daylight.")
                    )

                created = []
                if engine.startswith("lora:"):
                    if fal_client is None or not os.environ.get("FAL_KEY"):
                        return self._send_json({"error": "FAL_KEY not configured."}, HTTPStatus.BAD_REQUEST)
                    lora_id = engine.split(":", 1)[1]
                    loras = _load_json(LORAS_FILE, [])
                    rec = next((l for l in loras if l["id"] == lora_id), None)
                    if not rec or not rec.get("lora_url"):
                        return self._send_json({"error": f"LoRA {lora_id} not ready."}, HTTPStatus.BAD_REQUEST)
                    infer_ep = _lora_infer_endpoint(rec)
                    arch = _lora_arch(rec)
                    fal_size_map = {
                        "16:9": {"width": 1920, "height": 1088} if image_size in ("2K", "4K") else "landscape_16_9",
                        "4:3": {"width": 1600, "height": 1200} if image_size in ("2K", "4K") else "landscape_4_3",
                        "1:1": {"width": 1536, "height": 1536} if image_size in ("2K", "4K") else "square_hd",
                    }
                    fal_size = fal_size_map.get(aspect_ratio, "landscape_4_3")
                    trig = rec["trigger_word"]
                    full_prompt = f"{' '.join(desc_bits)}, in the style of {trig}"
                    import urllib.request
                    # Run in chunks of up to 4 per fal request
                    remaining = count
                    while remaining > 0:
                        batch_n = min(remaining, 4)
                        remaining -= batch_n
                        res = fal_client.subscribe(
                            infer_ep,
                            arguments={
                                "prompt": full_prompt,
                                "loras": [{"path": rec["lora_url"], "scale": float(body.get("lora_scale", 1.0))}],
                                "image_size": fal_size,
                                "num_images": batch_n,
                                "output_format": "png",
                            },
                        )
                        for item in res.get("images", []):
                            card_id = f"lora_{uuid.uuid4().hex[:8]}"
                            fname = f"{card_id}.png"
                            urllib.request.urlretrieve(item["url"], str(IMG_DIR / fname))
                            label = subject[:40] if subject else (scene[:40] if scene else f"{trig} render")
                            card = {
                                "id": card_id,
                                "name": label,
                                "vibe": " ".join(desc_bits),
                                "model": f"{arch}:{trig}",
                                "image": fname,
                                "status": "pending",
                                "deck": deck,
                                "created_at": int(time.time()),
                            }
                            with LOCK:
                                all_cards = _load_json(CARDS_FILE, [])
                                all_cards.insert(0, card)
                                _save_json(CARDS_FILE, all_cards)
                            created.append(card)
                    return self._send_json({"created": created})

                model = IMAGE_MODEL_FAST if engine == "vertex_fast" else IMAGE_MODEL_HQ
                cards = _load_json(CARDS_FILE, [])
                if style_ids:
                    id_set = set(style_ids)
                    style_cards = [c for c in cards if c["id"] in id_set]
                else:
                    style_cards = [c for c in cards if c.get("status") in ("superlike", "like")]
                style_cards.sort(key=lambda c: 0 if c.get("status") == "superlike" else 1)

                client = get_client()
                for i in range(count):
                    parts: list = []
                    for sc in style_cards[:4]:
                        sp = IMG_DIR / sc["image"]
                        if sp.exists():
                            parts.append(_image_part(sp))
                    if subject_b64 and "," in subject_b64:
                        hdr, b64 = subject_b64.split(",", 1)
                        mime = "image/png" if "png" in hdr else "image/jpeg"
                        parts.append(types.Part.from_bytes(data=base64.b64decode(b64), mime_type=mime))
                    if scene_b64 and "," in scene_b64:
                        hdr, b64 = scene_b64.split(",", 1)
                        mime = "image/png" if "png" in hdr else "image/jpeg"
                        parts.append(types.Part.from_bytes(data=base64.b64decode(b64), mime_type=mime))

                    style_clause = "Match the attached reference images. " if style_cards else ""
                    prompt = f"{style_clause}{' '.join(desc_bits)}"
                    parts.append(prompt)

                    img_cfg_kwargs = {"aspect_ratio": aspect_ratio}
                    if model == IMAGE_MODEL_HQ and image_size in ("1K", "2K", "4K"):
                        img_cfg_kwargs["image_size"] = image_size

                    resp = client.models.generate_content(
                        model=model,
                        contents=parts,
                        config=types.GenerateContentConfig(
                            response_modalities=["IMAGE"],
                            image_config=types.ImageConfig(**img_cfg_kwargs),
                        ),
                    )
                    bump_stat("images", 1)
                    img_bytes = None
                    mime = "image/jpeg"
                    for cand in resp.candidates or []:
                        for part in cand.content.parts or []:
                            if part.inline_data and part.inline_data.data:
                                img_bytes = part.inline_data.data
                                mime = part.inline_data.mime_type or "image/jpeg"
                                break
                        if img_bytes:
                            break
                    if not img_bytes:
                        raise RuntimeError(f"Model {model} returned no image bytes.")
                    ext = ".png" if "png" in mime else ".jpg"
                    card_id = f"wsk_{uuid.uuid4().hex[:8]}"
                    fname = f"{card_id}{ext}"
                    (IMG_DIR / fname).write_bytes(img_bytes)
                    label = subject[:40] if subject else (scene[:40] if scene else f"Mix #{i+1}")
                    card = {
                        "id": card_id,
                        "name": label,
                        "vibe": " ".join(desc_bits),
                        "model": f"{model} ({image_size})",
                        "image": fname,
                        "status": "pending",
                        "deck": deck,
                        "created_at": int(time.time()),
                    }
                    with LOCK:
                        all_cards = _load_json(CARDS_FILE, [])
                        all_cards.insert(0, card)
                        _save_json(CARDS_FILE, all_cards)
                    created.append(card)
                return self._send_json({"created": created})

            if p == "/api/refine":
                cid = body.get("card_id")
                instruction = (body.get("instruction") or "").strip()
                if not cid or not instruction:
                    return self._send_json({"error": "card_id and instruction required"}, HTTPStatus.BAD_REQUEST)
                model = IMAGE_MODEL_HQ if body.get("hq", True) else IMAGE_MODEL_FAST
                cards = _load_json(CARDS_FILE, [])
                target = next((c for c in cards if c["id"] == cid), None)
                if not target:
                    return self._send_json({"error": "card not found"}, HTTPStatus.NOT_FOUND)
                target_path = IMG_DIR / target["image"]
                if not target_path.exists():
                    return self._send_json({"error": "card image missing"}, HTTPStatus.NOT_FOUND)

                aspect_ratio = body.get("aspect_ratio") or "4:3"
                image_size = body.get("image_size") or "2K"
                img_cfg_kwargs = {"aspect_ratio": aspect_ratio}
                if model == IMAGE_MODEL_HQ and image_size in ("1K", "2K", "4K"):
                    img_cfg_kwargs["image_size"] = image_size

                client = get_client()
                parts: list = [_image_part(target_path)]
                parts.append(
                    f"Edit this exact image while preserving its 3D game screenshot style, geometry, textures, lighting, and sky. Change: {instruction}."
                )
                resp = client.models.generate_content(
                    model=model,
                    contents=parts,
                    config=types.GenerateContentConfig(
                        response_modalities=["IMAGE"],
                        image_config=types.ImageConfig(**img_cfg_kwargs),
                    ),
                )
                bump_stat("images", 1)
                img_bytes = None
                mime = "image/jpeg"
                for cand in resp.candidates or []:
                    for part in cand.content.parts or []:
                        if part.inline_data and part.inline_data.data:
                            img_bytes = part.inline_data.data
                            mime = part.inline_data.mime_type or "image/jpeg"
                            break
                    if img_bytes:
                        break
                if not img_bytes:
                    raise RuntimeError(f"Model {model} returned no image bytes.")
                ext = ".png" if "png" in mime else ".jpg"
                card_id = f"ref_{uuid.uuid4().hex[:8]}"
                fname = f"{card_id}{ext}"
                (IMG_DIR / fname).write_bytes(img_bytes)
                card = {
                    "id": card_id,
                    "name": f"{target['name']} (refined)",
                    "vibe": f"{target.get('vibe', '')} | Refine: {instruction}",
                    "model": model,
                    "image": fname,
                    "status": "pending",
                    "deck": _normalize_deck(target.get("deck")),
                    "created_at": int(time.time()),
                }
                with LOCK:
                    all_cards = _load_json(CARDS_FILE, [])
                    all_cards.insert(0, card)
                    _save_json(CARDS_FILE, all_cards)
                return self._send_json({"card": card})

            if p == "/api/vote":
                cid = body.get("id")
                status = body.get("status")
                deck_override = body.get("deck")
                if status is not None and status not in ("like", "nope", "superlike", "pending"):
                    return self._send_json({"error": "invalid status"}, HTTPStatus.BAD_REQUEST)
                with LOCK:
                    cards = _load_json(CARDS_FILE, [])
                    for c in cards:
                        if c["id"] == cid:
                            if status is not None:
                                c["status"] = status
                            if deck_override in VALID_DECKS:
                                c["deck"] = deck_override
                            break
                    _save_json(CARDS_FILE, cards)
                return self._send_json({"ok": True})

            if p == "/api/extract-bible":
                cards = _load_json(CARDS_FILE, [])
                liked = [c for c in cards if c.get("status") in ("like", "superlike")]
                bible = extract_style_bible(liked)
                return self._send_json({"bible": bible})

            if p == "/api/export-drawthings":
                deck = _normalize_deck(body.get("deck"))
                cards = _load_json(CARDS_FILE, [])
                liked = [c for c in cards if c.get("status") in ("like", "superlike") and _normalize_deck(c.get("deck")) == deck]
                if not liked:
                    return self._send_json({"error": f"No kept cards in '{deck}' deck yet."}, HTTPStatus.BAD_REQUEST)
                raw_trig = (body.get("trigger_word") or f"kolmo_{deck}").lower()
                trigger = re.sub(r"[^a-z0-9_]+", "_", raw_trig).strip("_")[:24] or f"kolmo_{deck}"
                out_dir = DATA_DIR / f"drawthings_{trigger}"
                out_dir.mkdir(parents=True, exist_ok=True)
                for old in out_dir.iterdir():
                    if old.is_file():
                        old.unlink(missing_ok=True)
                import shutil
                written = 0
                for i, c in enumerate(liked):
                    img_p = IMG_DIR / c["image"]
                    if not img_p.exists():
                        continue
                    stem = f"{i+1:02d}_{c['id']}"
                    shutil.copy2(img_p, out_dir / f"{stem}{img_p.suffix}")
                    cap = _caption_for_style_lora(img_p, trigger, c.get("deck") or deck, card_id=c["id"])
                    (out_dir / f"{stem}.txt").write_text(cap)
                    written += 1
                try:
                    subprocess.Popen(["open", str(out_dir)])
                except Exception:
                    pass
                return self._send_json({"folder": str(out_dir), "count": written})

            if p == "/api/reveal-lora":
                fname = Path(body.get("local_file") or "").name
                target_f = LORA_DIR / fname if fname else LORA_DIR
                try:
                    if fname and target_f.exists():
                        subprocess.Popen(["open", "-R", str(target_f)])
                    else:
                        subprocess.Popen(["open", str(LORA_DIR)])
                except Exception:
                    pass
                return self._send_json({"ok": True, "path": str(target_f)})

            if p == "/api/reveal-mesh":
                fname = Path(body.get("mesh_file") or "").name
                target_f = MESH_DIR / fname if fname else MESH_DIR
                try:
                    if fname and target_f.exists():
                        subprocess.Popen(["open", "-R", str(target_f)])
                    else:
                        subprocess.Popen(["open", str(MESH_DIR)])
                except Exception:
                    pass
                return self._send_json({"ok": True, "path": str(target_f)})

            if p == "/api/to-3d":
                if fal_client is None or not os.environ.get("FAL_KEY"):
                    return self._send_json({"error": "FAL_KEY not configured."}, HTTPStatus.BAD_REQUEST)
                cid = body.get("card_id")
                model_key = body.get("model") or "lowpoly"
                rig = bool(body.get("rig", False))
                face_count = max(1000, min(int(body.get("face_count", 4000)), 20000))
                cards = _load_json(CARDS_FILE, [])
                target = next((c for c in cards if c["id"] == cid), None)
                if not target:
                    return self._send_json({"error": "card not found"}, HTTPStatus.NOT_FOUND)
                img_p = IMG_DIR / target["image"]
                if not img_p.exists():
                    return self._send_json({"error": "card image missing"}, HTTPStatus.NOT_FOUND)

                img_url = fal_client.upload_file(str(img_p))
                if model_key == "idol":
                    ep = "speridlabs/idol/max/turbo"
                    res = fal_client.subscribe(
                        ep,
                        arguments={
                            "image_url": img_url,
                            "image_type": "synthetic",
                            "rig": rig,
                        },
                    )
                    mesh_obj = (res or {}).get("rigged_character_glb") or (res or {}).get("game_glb") or (res or {}).get("model_glb") or {}
                else:
                    ep = "hyper3d/lowpoly/image-to-3d"
                    res = fal_client.subscribe(
                        ep,
                        arguments={
                            "image_urls": [img_url],
                            "geometry_file_format": "glb",
                            "face_count": face_count,
                            "mesh_mode": "Quad",
                            "material": "Shaded",
                            "rigging": rig,
                        },
                    )
                    mesh_obj = (
                        (res or {}).get("rigged_model_mesh")
                        or (res or {}).get("model_mesh")
                        or ((res or {}).get("rigged_model_meshes") or [None])[0]
                        or ((res or {}).get("model_meshes") or [None])[0]
                        or {}
                    )

                glb_url = mesh_obj.get("url") if isinstance(mesh_obj, dict) else None
                if not glb_url:
                    raise RuntimeError(f"{ep} returned no .glb URL: {res}")

                import urllib.request
                slug = re.sub(r"[^a-z0-9_]+", "_", (target.get("name") or cid).lower()).strip("_")[:28] or cid
                fname = f"{slug}_{model_key}_{uuid.uuid4().hex[:5]}.glb"
                urllib.request.urlretrieve(glb_url, str(MESH_DIR / fname))
                with LOCK:
                    all_cards = _load_json(CARDS_FILE, [])
                    for c in all_cards:
                        if c["id"] == cid:
                            c["mesh_file"] = fname
                            c["mesh_model"] = ep
                            break
                    _save_json(CARDS_FILE, all_cards)
                return self._send_json({"mesh_file": fname, "endpoint": ep})

            if p == "/api/train-lora":
                if fal_client is None or not os.environ.get("FAL_KEY"):
                    return self._send_json({"error": "FAL_KEY not configured."}, HTTPStatus.BAD_REQUEST)
                deck = _normalize_deck(body.get("deck"))
                arch = body.get("arch") or DEFAULT_TRAINER
                if arch not in LORA_TRAINERS:
                    return self._send_json({"error": f"Unknown trainer '{arch}'."}, HTTPStatus.BAD_REQUEST)
                spec = LORA_TRAINERS[arch]
                cards = _load_json(CARDS_FILE, [])
                req_ids = body.get("card_ids") or []
                if req_ids:
                    id_set = set(req_ids)
                    selected = [c for c in cards if c["id"] in id_set]
                else:
                    selected = [
                        c for c in cards
                        if c.get("status") in ("like", "superlike") and _normalize_deck(c.get("deck")) == deck
                    ]
                if len(selected) < 4:
                    return self._send_json(
                        {"error": f"Need at least 4 cards in '{deck}' deck (currently {len(selected)}; 10–25 is ideal)."},
                        HTTPStatus.BAD_REQUEST,
                    )
                selected = selected[:30]
                default_trig = f"kolmo_{deck}"
                raw_trig = (body.get("trigger_word") or default_trig).lower()
                trigger = re.sub(r"[^a-z0-9_]+", "_", raw_trig).strip("_")[:24] or default_trig
                raw_steps = max(300, min(int(body.get("steps", 1000)), 4000))
                mult = spec.get("step_multiple", 1)
                steps = max(mult, int(round(raw_steps / mult)) * mult) if mult > 1 else raw_steps
                est_usd = round(steps * spec["cost_per_step"], 2)

                lora_id = f"lora_{uuid.uuid4().hex[:6]}"
                rec = {
                    "id": lora_id,
                    "deck": deck,
                    "arch": arch,
                    "arch_label": spec["label"],
                    "infer_endpoint": spec["infer_endpoint"],
                    "est_usd": est_usd,
                    "trigger_word": trigger,
                    "steps": steps,
                    "image_count": len(selected),
                    "dataset_ids": [c["id"] for c in selected],
                    "status": "running",
                    "started_at": int(time.time()),
                    "logs": [f"[{time.strftime('%H:%M:%S')}] Starting {spec['label']} LoRA '{trigger}' [{deck}] ({len(selected)} imgs, {steps} steps, est ${est_usd:.2f})..."],
                    "samples": [],
                }
                with LOCK:
                    loras = _load_json(LORAS_FILE, [])
                    loras.insert(0, rec)
                    _save_json(LORAS_FILE, loras)

                t = threading.Thread(
                    target=run_fal_lora_job,
                    args=(lora_id, trigger, steps, selected, deck, arch),
                    daemon=True,
                )
                t.start()
                return self._send_json({"lora": rec})

            if p == "/api/test-lora":
                if fal_client is None or not os.environ.get("FAL_KEY"):
                    return self._send_json({"error": "FAL_KEY not configured."}, HTTPStatus.BAD_REQUEST)
                lora_id = body.get("lora_id")
                lora_url = body.get("lora_url")
                trigger = body.get("trigger_word", "c12_custom_style")
                extra_loras = body.get("loras")  # Optional multi-LoRA stack: [{"lora_id", "path", "scale", "trigger_word"}]
                subject = (body.get("prompt") or "urban street corner with parked car and pedestrian, daylight").strip()
                aspect = body.get("aspect_ratio", "16:9")
                fal_size = {"width": 1920, "height": 1088} if aspect == "16:9" else ({"width": 1600, "height": 1200} if aspect == "4:3" else {"width": 1536, "height": 1536})

                all_loras = _load_json(LORAS_FILE, [])
                by_id = {l["id"]: l for l in all_loras}

                if extra_loras and isinstance(extra_loras, list):
                    archs = {_lora_arch(by_id[item["lora_id"]]) for item in extra_loras if item.get("lora_id") in by_id}
                    if len(archs) > 1:
                        return self._send_json({"error": f"Cannot stack LoRAs trained on different base models ({', '.join(sorted(archs))})."}, HTTPStatus.BAD_REQUEST)
                    lora_weights = [{"path": item["path"], "scale": float(item.get("scale", 0.9))} for item in extra_loras if item.get("path")]
                    trigs = [item.get("trigger_word") for item in extra_loras if item.get("trigger_word")]
                    full_prompt = f"{subject}, in the style of {', '.join(trigs)}" if trigs else subject
                    target_lora_id = extra_loras[0].get("lora_id") or lora_id
                else:
                    lora_weights = [{"path": lora_url, "scale": float(body.get("scale", 1.0))}]
                    full_prompt = f"{subject}, in the style of {trigger}"
                    target_lora_id = lora_id

                target_rec = by_id.get(target_lora_id) or {}
                infer_ep = _lora_infer_endpoint(target_rec)

                res = fal_client.subscribe(
                    infer_ep,
                    arguments={
                        "prompt": full_prompt,
                        "loras": lora_weights,
                        "image_size": fal_size,
                        "num_images": 1,
                        "output_format": "png",
                    },
                )
                img_url = res["images"][0]["url"]
                import urllib.request
                fname = f"lora_test_{uuid.uuid4().hex[:8]}.png"
                urllib.request.urlretrieve(img_url, str(IMG_DIR / fname))
                with LOCK:
                    loras = _load_json(LORAS_FILE, [])
                    for l in loras:
                        if l["id"] == target_lora_id:
                            l.setdefault("samples", []).insert(0, {"image": fname, "prompt": full_prompt})
                            break
                    _save_json(LORAS_FILE, loras)
                return self._send_json({"image": fname})

            if p == "/api/build-tileset":
                bible = _load_json(BIBLE_FILE, None)
                raw_prefix = (body.get("prefix") or (bible or {}).get("prefix") or "custom").lower()
                prefix = re.sub(r"[^a-z0-9_]+", "_", raw_prefix).strip("_")[:12] or "custom"
                theme = (body.get("theme") or (bible or {}).get("summary") or "Clean daylight 3D urban modular facade").strip()
                pieces = [k for k in (body.get("pieces") or ["wall", "window", "door"]) if k in PIECE_SPECS]
                if not pieces:
                    pieces = ["wall"]

                job_id = f"job_{uuid.uuid4().hex[:6]}"
                job = {
                    "id": job_id,
                    "prefix": prefix,
                    "theme": theme,
                    "pieces": pieces,
                    "status": "running",
                    "started_at": int(time.time()),
                    "logs": [f"[{time.strftime('%H:%M:%S')}] Starting C12 Tileset Agent for '{prefix}' ({', '.join(pieces)})..."],
                    "results": [],
                }
                with LOCK:
                    jobs = _load_json(JOBS_FILE, [])
                    jobs.insert(0, job)
                    _save_json(JOBS_FILE, jobs)

                t = threading.Thread(
                    target=run_tileset_agent_job,
                    args=(job_id, prefix, theme, pieces, bible),
                    daemon=True,
                )
                t.start()
                return self._send_json({"job": job})

            self.send_error(HTTPStatus.NOT_FOUND)
        except Exception as e:
            return self._send_json({"error": str(e)}, HTTPStatus.INTERNAL_SERVER_ERROR)


def main():
    print(f"CubicWave Style Studio -> http://127.0.0.1:{PORT}")
    print(f"Vertex AI Project: {PROJECT_ID} ({LOCATION}) | Text: {TEXT_MODEL} | Image: {IMAGE_MODEL_FAST}")
    srv = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    srv.serve_forever()


if __name__ == "__main__":
    main()
