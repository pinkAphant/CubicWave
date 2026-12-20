#!/usr/bin/env python3
"""Local Gradio app: prompt -> local sand3d v6 model (llama-server) -> build GLB -> reward score -> 3D preview.
Phone-first tabs: Request, Rate (one unrated item at a time), Chat; plus Browse and Batch.

  uv run --with gradio --with "transformers>=5.26" --with torch --with xgrammar --with tiktoken --with sentencepiece \
     --with protobuf --with datasets --with peft --with trl --with huggingface_hub python tools/sand3d_app.py

Or one command that also starts the model server: powershell -ExecutionPolicy Bypass -File tools\\sand3d_app.ps1
"""
from __future__ import annotations

import html
import json
import os
import re
import subprocess
import sys
import time
import urllib.request
import uuid
from pathlib import Path

import gradio as gr

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import bench_v6_gguf_50 as bench  # noqa: E402
import hf_train_sand3d_v6_rlvr as trainer_mod  # noqa: E402
import rescore_fixed as strict  # noqa: E402
import sand3d_triage as triage  # noqa: E402
from transformers import AutoTokenizer  # noqa: E402

SERVER = "http://127.0.0.1:8080"
GALLERY = ROOT / "renders" / "app_gallery"
WISHLIST_ACC = ROOT / "renders" / "wishlist_run" / "accepted"
WISHLIST_PREV = ROOT / "renders" / "wishlist_run" / "previews"
WISHLIST_RES = ROOT / "renders" / "wishlist_run" / "results.jsonl"
WISHLIST_QUEUE = ROOT / "docs" / "metropolis-work-orders" / "mega_wishlist_queue.jsonl"
WISHLIST_LOG = Path(r"D:\AI\wishlist_run.log")
RATINGS = GALLERY / "ratings.jsonl"
TRIAGE_LOG = GALLERY / "human_triage.jsonl"
KEPT_MANIFEST = GALLERY / "human_kept_library.json"
GALLERY.mkdir(parents=True, exist_ok=True)
WISHLIST_PREV.mkdir(parents=True, exist_ok=True)
PY = str(ROOT / ".venv-sand3d" / "Scripts" / "python.exe")
tok = AutoTokenizer.from_pretrained(str(bench.DEFAULT_TOKENIZER), trust_remote_code=True)

_batch_proc: subprocess.Popen | None = None

EXAMPLES = [
    "900x400x750 mm pine workbench seated at z=0: `pine` (#c89b6a) top, four square legs and a lower shelf",
    "500x320x1950 mm oak grandfather clock seated at z=0: `oak` (#5c3a21) stepped case, `brass` (#d4a843) pendulum, `glass` (#cfe8f0) dial door",
    "450x450x900 mm steel bar stool seated at z=0: `steel` (#8a8f98) legs and foot ring, `leather` (#6b3e26) round seat",
]
SCORE_PARTS = {"s1_exec_and_materials": ("runs + materials", 0.15), "s2_floor_and_dims": ("floor + size", 0.20),
               "s3_connectivity_and_zfight": ("connected, no z-fight", 0.25), "s4_joints_and_khr": ("joints + GLB", 0.15),
               "s5_structural_fidelity": ("real detail", 0.25)}

BUILD = """
import importlib.util, sys
sys.path.insert(0, sys.argv[3]); sys.path.insert(0, sys.argv[4])
from export_khr import export_piece
spec = importlib.util.spec_from_file_location("piece", sys.argv[1]); m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
export_piece(m.build(), sys.argv[2], getattr(m, "PIECE_META", None))
import bpy, mathutils, render_previews as rp
rp.mathutils = mathutils
rp.s3d.empty_scene()
rp.render(sys.argv[1].removesuffix(".py"), sys.argv[5])  # absolute paths override rp's own folders
"""

STUDIO_CSS = """
.gradio-container { max-width: 1100px !important; margin: 0 auto !important; padding: 0 !important; box-sizing: border-box; }
.gradio-container .main.fillable { padding: 8px 12px !important; box-sizing: border-box; }
.pill { display: inline-block; margin: 2px 4px 2px 0; padding: 3px 10px; border-radius: 999px; font-size: 13px; font-weight: 600;
        background: #374151; color: #e5e7eb; }
.pill-ok { background: #064e3b; color: #a7f3d0; }
.pill-warn { background: #78350f; color: #fde68a; }
.pill-bad { background: #7f1d1d; color: #fecaca; }
.score { font-size: 26px; font-weight: 700; margin-right: 10px; }
.why { margin: 6px 0; overflow-wrap: anywhere; }
.thumb button, button.thumb { min-height: 56px; font-size: 24px; }
.prog-outer { width: 100%; height: 14px; background: #1f2937; border-radius: 999px; overflow: hidden; }
.prog-inner { height: 100%; background: #22c55e; transition: width 0.3s ease; }
"""


def _build_glb(py_path: Path, glb_path: Path) -> str | None:
    p = subprocess.run([PY, "-c", BUILD, str(py_path), str(glb_path), str(ROOT / "sand3d"), str(ROOT),
                        str(WISHLIST_PREV / f"{py_path.stem}.png")],
                       capture_output=True, text=True, timeout=120)
    return None if glb_path.is_file() else (p.stderr or p.stdout)[-600:]


def _format_score_html(pid: str, reward: float | None, breakdown: dict | None, meta: str = "", err: str | None = None,
                       reasons: list[str] | None = None) -> str:
    tag = html.escape(" • ".join(x for x in (pid, meta) if x))
    if reward is None:
        return f"<div class='why'>{tag}</div>"
    out = f"<div><span class='score'>{reward:.2f}</span><span style='opacity:.7'>{tag}</span></div>"
    if reasons == []:
        out += "<div class='why'><span class='pill pill-ok'>No problems found</span></div>"
    for why in reasons or []:
        size = re.search(r"world sorted extents \[(.*?)\] mm != target \[(.*?)\]", why)
        if "zfight" in why:
            label, cls, text = "Z-fighting", "pill-bad", why.split("faces:")[-1]
        elif size:
            got, want = (" × ".join(f"{float(x):.0f}" for x in g.split(",")) for g in size.groups())
            label, cls, text = "Wrong size", "pill-bad", f"got {got} mm, wanted {want} mm (smallest side first)"
        elif "disconnected" in why:
            label, cls, text = "Not connected", "pill-bad", why.split(": ", 1)[-1]
        else:
            label, cls, text = ("Problem", "pill-bad", why) if reward == 0 else ("Note", "pill-warn", why)
        out += f"<div class='why'><span class='pill {cls}'>{label}</span>{html.escape(text)}</div>"
    if err:
        out += f"<pre class='why' style='white-space:pre-wrap;font-size:12px'>{html.escape(err)}</pre>"
    parts = ""
    for k, v in (breakdown or {}).items():
        name, top = SCORE_PARTS.get(k, (k, 1.0))
        parts += f"<span class='pill {'pill-ok' if v >= top - 0.005 else 'pill-warn' if v > 0 else 'pill-bad'}'>{name} {v:.2f}/{top:.2f}</span>"
    return out + (f"<details class='why'><summary>Score breakdown</summary>{parts}</details>" if parts else "")


def _spec(pid: str, prompt: str, w: float = 0, d: float = 0, h: float = 0, tri_budget: float = 0) -> dict:
    """Request row for the prompt formatter and scorer. Size boxes win; otherwise a 'WxDxH mm' in the prompt; otherwise no size check."""
    size = re.search(r"(\d+)\s*[x×]\s*(\d+)\s*[x×]\s*(\d+)\s*mm", prompt)
    dims = sorted([w, d, h]) if all((w, d, h)) else sorted(map(int, size.groups())) if size else None
    return {"id": pid, "prompt": prompt, "dims_mm": dims, "joints": [], "tri_budget": int(tri_budget or 0) or None}


def _score(r: dict, code: str) -> dict:
    sc = strict.score_codes(trainer_mod._BPY_REWARD_SUBPROCESS, PY, [(r, code)])[0]
    return {"reward": sc["new"], "breakdown": sc["breakdown"], "reasons": sc["reasons"]}


def _build_score_save(r: dict, code: str, model: str | None, meta_s: str):
    """Score + build + render one program and log it to gallery.jsonl. Returns (glb, status_html)."""
    pid = r["id"]
    sc = _score(r, code)
    py_path, glb_path = GALLERY / f"{pid}.py", GALLERY / f"{pid}.glb"
    py_path.write_text(code, encoding="utf-8")
    err = _build_glb(py_path, glb_path)
    glb = str(glb_path) if glb_path.is_file() else None
    with (GALLERY / "gallery.jsonl").open("a", encoding="utf-8") as f:
        f.write(json.dumps({**r, **sc, "glb": bool(glb), "model": model, "code": code}) + "\n")
    return glb, _format_score_html(pid, sc["reward"], sc["breakdown"], meta_s, f"GLB build failed:\n{err}" if err else None, sc["reasons"])


def _load_gallery_meta() -> dict[str, dict]:
    meta: dict[str, dict] = {}
    for path in (GALLERY / "gallery.jsonl", WISHLIST_RES):
        if path.is_file():
            for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
                if not line.strip():
                    continue
                try:
                    row = json.loads(line)
                    if row.get("id"):
                        meta[row["id"]] = row
                except Exception:
                    pass
    return meta


def _initial_state():
    glbs = sorted(GALLERY.glob("*.glb"), key=lambda p: p.stat().st_mtime, reverse=True)
    if glbs:
        g = glbs[0]
        py_p = GALLERY / f"{g.stem}.py"
        code = py_p.read_text(encoding="utf-8") if py_p.is_file() else ""
        meta = _load_gallery_meta().get(g.stem)
        if meta and meta.get("breakdown") is not None:
            dims = meta.get("dims_mm")
            dim_s = "x".join(str(int(x)) for x in dims) + "mm" if dims else ""
            return str(g), code, _format_score_html(g.stem, meta.get("reward", 0.0), meta.get("breakdown"), dim_s, reasons=meta.get("reasons")), g.stem
        if code:
            sc = _score(_spec(g.stem, ""), code)
            return str(g), code, _format_score_html(g.stem, sc["reward"], sc["breakdown"], "startup", reasons=sc["reasons"]), g.stem
        return str(g), code, _format_score_html(g.stem, None, None, f"Loaded {g.name}"), g.stem
    return None, "", _format_score_html("", None, None, "Ready"), ""


def generate(prompt: str, w: float, d: float, h: float, tri_budget: int, temperature: float):
    if not prompt.strip():
        raise gr.Error("Type what you want first.", print_exception=False)
    r = _spec("app_" + uuid.uuid4().hex[:8], prompt, w, d, h, tri_budget)
    t0 = time.time()
    yield gr.skip(), gr.skip(), _format_score_html("", None, None, "Step 1 of 2: the model is writing the program (about 15 s)…"), gr.skip()
    resp = bench._post(f"{SERVER}/completion", {"prompt": trainer_mod.format_grpo_example(tok, r)["prompt"], "n_predict": 1536,
                                                "temperature": temperature, "seed": int(time.time()) % 100000, "cache_prompt": False}, timeout=300)
    code = trainer_mod.extract_python_code(resp.get("content", ""))
    yield gr.skip(), code, _format_score_html("", None, None, "Step 2 of 2: building, rendering and scoring…"), gr.skip()
    meta_s = f"{resp.get('tokens_predicted')} tok • {time.time()-t0:.0f}s"
    glb, status_html = _build_score_save(r, code, Path(resp.get("model") or "").name or None, meta_s)
    yield glb, code, status_html, r["id"]


def compile_code(code: str, source_pid: str, prompt: str, w: float, d: float, h: float, tri_budget: int):
    """Edited code is scored against the request of the item it came from; the form is only used when there is none."""
    pid = "edit_" + uuid.uuid4().hex[:8]
    src = _load_gallery_meta().get(source_pid)
    r = {**_spec(pid, prompt, w, d, h, tri_budget), **{k: src[k] for k in ("prompt", "dims_mm", "joints", "tri_budget") if k in src}} if src \
        else _spec(pid, prompt, w, d, h, tri_budget)
    glb, status_html = _build_score_save(r, code, None, "edited by hand")
    return glb, status_html, pid


def queue_to_wishlist(prompt: str, w: float, d: float, h: float, tri_budget: int, item_id: str):
    pid = (item_id or "").strip() or ("custom_" + uuid.uuid4().hex[:8])
    dims = [int(x) for x in _spec(pid, prompt, w, d, h)["dims_mm"] or (1000, 1000, 1000)]
    row = {"id": pid, "category": "custom", "placement_class": "metric", "room_roles": [],
           "mount_surface": "floor", "dims_mm": dims, "joints": [], "tri_budget": int(tri_budget) or 1200,
           "tier": "custom", "prompt": prompt}
    with WISHLIST_QUEUE.open("a", encoding="utf-8") as f:
        f.write(json.dumps(row) + "\n")
    return _format_score_html(pid, None, None, f"Added to {WISHLIST_QUEUE.name}")


def rate(pid: str, rating: str, note: str):
    """Append one self-contained rating row. Returns (message, note box value)."""
    row = _load_gallery_meta().get(pid)
    if not row:
        return f"Not saved: no request is on record for {pid or 'an empty selection'}", note
    source = _asset_paths(pid)[0]
    triage.append_triage_records(RATINGS, [{
        "id": pid, "prompt": row.get("prompt"), "dims_mm": row.get("dims_mm"), "tri_budget": row.get("tri_budget"),
        "program": row.get("code") or (Path(source).read_text(encoding="utf-8") if source else None),
        "score": row.get("reward"), "breakdown": row.get("breakdown"), "reasons": row.get("reasons"),
        "rating": rating, "note": (note or "").strip(), "timestamp": triage.utc_timestamp(), "model": row.get("model"),
    }])
    return f"Saved {rating} for {pid}", ""


def next_unrated(skipped: list[str]):
    """Newest rendered item without a rating. Returns (id, picture, request + score html)."""
    rated = {json.loads(l)["id"] for l in RATINGS.read_text(encoding="utf-8").splitlines() if l.strip()} if RATINGS.is_file() else set()
    meta = _load_gallery_meta()
    todo = [p for p in WISHLIST_PREV.glob("*.png") if p.stem in meta and p.stem not in rated and p.stem not in skipped]
    if not todo:
        return "", None, "<div class='why'>Nothing left to rate. Request something new.</div>"
    png = max(todo, key=lambda p: p.stat().st_mtime)
    m = meta[png.stem]
    return png.stem, str(png), (f"<div class='why'>{html.escape(m.get('prompt') or '')}</div>"
                                + _format_score_html(png.stem, m.get("reward"), m.get("breakdown"), f"{len(todo)} left", reasons=m.get("reasons")))


def rate_and_next(pid: str, rating: str, note: str, skipped: list[str]):
    if not pid:
        return *next_unrated(skipped), note, skipped
    if rating == "skip":
        skipped = [*skipped, pid]
    else:
        msg, note = rate(pid, rating, note)
        gr.Info(msg, duration=2)
    return *next_unrated(skipped), note, skipped


def _asset_paths(asset_id: str) -> tuple[str | None, str | None]:
    source = WISHLIST_ACC / f"{asset_id}.py"
    if not source.is_file():
        source = GALLERY / f"{asset_id}.py"
    glb = GALLERY / f"{asset_id}.glb"
    return str(source) if source.is_file() else None, str(glb) if glb.is_file() else None


def triage_asset(pid: str, state: str, reason: str):
    try:
        meta = _load_gallery_meta().get(pid, {})
        source, glb = _asset_paths(pid)
        record = triage.make_triage_record(pid, state, reason, source=source, glb=glb, meta=meta)
        triage.append_triage_records(TRIAGE_LOG, [record])
    except ValueError as exc:
        return str(exc)
    messages = {
        "keep": "Human-kept library candidate",
        "repair": "Repair intent recorded; source is unchanged until you explicitly compile",
        "regenerate": "Regeneration queued; original source and GLB preserved",
        "untriaged": "Returned to untriaged; history preserved",
    }
    return f"{messages[state]}: {pid}"


def find_related(pid: str, scope: str):
    if not pid:
        return gr.CheckboxGroup(choices=[], value=[])
    related = triage.related_asset_ids(pid, _load_gallery_meta(), scope)
    return gr.CheckboxGroup(choices=[(asset_id, asset_id) for asset_id in related[:200]], value=[])


def queue_related_repairs(asset_ids: list[str] | None, reason: str):
    if not asset_ids:
        return "Select related assets to queue for repair"
    meta = _load_gallery_meta()
    records = []
    for asset_id in asset_ids:
        source, glb = _asset_paths(asset_id)
        records.append(triage.make_triage_record(
            asset_id, "repair", reason, source=source, glb=glb, meta=meta.get(asset_id, {}),
        ))
    triage.append_triage_records(TRIAGE_LOG, records)
    return f"Queued {len(asset_ids)} related assets for repair; no source or GLB was changed"


def export_kept_library():
    records = triage.load_triage_records(TRIAGE_LOG)
    meta = _load_gallery_meta()
    paths = {asset_id: _asset_paths(asset_id) for asset_id in set(meta) | {r["asset_id"] for r in records}}
    manifest = triage.build_kept_manifest(
        records, meta,
        {asset_id: values[0] for asset_id, values in paths.items()},
        {asset_id: values[1] for asset_id, values in paths.items()},
    )
    KEPT_MANIFEST.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return str(KEPT_MANIFEST)


def get_gallery_items(search: str = "", sort_by: str = "Newest", triage_filter: str = "All"):
    meta = _load_gallery_meta()
    latest = triage.latest_triage(triage.load_triage_records(TRIAGE_LOG))
    imgs = [p for p in WISHLIST_PREV.glob("*.png") if p.name != "contact_sheet.png"]
    q = (search or "").strip().lower()
    if q:
        imgs = [p for p in imgs if q in p.stem.lower() or q in str(meta.get(p.stem, {}).get("category", "")).lower()]
    if triage_filter != "All":
        wanted = triage_filter.lower()
        imgs = [p for p in imgs if latest.get(p.stem, {}).get("state", "untriaged") == wanted]
    if sort_by == "Technical reward: High → Low":
        imgs.sort(key=lambda p: meta.get(p.stem, {}).get("reward", -1.0), reverse=True)
    elif sort_by == "Technical reward: Low → High":
        imgs.sort(key=lambda p: meta.get(p.stem, {}).get("reward", 99.0))
    elif sort_by == "Recently triaged":
        imgs.sort(key=lambda p: latest.get(p.stem, {}).get("timestamp", ""), reverse=True)
    elif sort_by == "Name A → Z":
        imgs.sort(key=lambda p: p.stem.lower())
    else:
        imgs.sort(key=lambda p: p.stat().st_mtime, reverse=True)
    items = []
    for path in imgs:
        state = latest.get(path.stem, {}).get("state", "untriaged")
        details = [f"human: {state}"]
        if "reward" in meta.get(path.stem, {}):
            details.append(f"technical: {meta[path.stem]['reward']:.2f}")
        items.append((str(path), f"{path.stem} ({' • '.join(details)})"))
    return items


def render_more_thumbs(search: str, sort_by: str, triage_filter: str):
    rendered = {p.stem for p in WISHLIST_PREV.glob("*.png")}
    todo = [p for p in sorted(WISHLIST_ACC.glob("*.py")) if p.stem not in rendered][:24] if WISHLIST_ACC.is_dir() else []
    if todo:
        n_total = len(rendered) + len(todo)
        subprocess.run([PY, str(ROOT / "tools" / "render_wishlist_sheet.py"), str(n_total)],
                       cwd=str(ROOT), capture_output=True, text=True, timeout=180)
    items = get_gallery_items(search, sort_by, triage_filter)
    return items, f"Gallery: {len(items)} thumbnails"


def on_gallery_select(evt: gr.SelectData, search: str, sort_by: str, triage_filter: str):
    items = get_gallery_items(search, sort_by, triage_filter)
    if evt.index >= len(items):
        return None, "", _format_score_html("", None, None, "Invalid selection"), "", gr.Tabs(selected="gen")
    item_id = Path(items[evt.index][0]).stem
    py_path = WISHLIST_ACC / f"{item_id}.py"
    if not py_path.is_file():
        py_path = GALLERY / f"{item_id}.py"
    glb_path = GALLERY / f"{item_id}.glb"
    code = py_path.read_text(encoding="utf-8") if py_path.is_file() else ""
    if not glb_path.is_file() and py_path.is_file():
        err = _build_glb(py_path, glb_path)
        if err:
            return None, code, _format_score_html(item_id, 0.0, None, "GLB failed", err), item_id, gr.Tabs(selected="gen")
    meta = _load_gallery_meta().get(item_id)
    if meta and meta.get("breakdown") is not None:
        status_html = _format_score_html(item_id, meta.get("reward", 0.0), meta.get("breakdown"), "gallery", reasons=meta.get("reasons"))
    elif code:
        sc = _score(_spec(item_id, ""), code)
        status_html = _format_score_html(item_id, sc["reward"], sc["breakdown"], "gallery", reasons=sc["reasons"])
    else:
        status_html = _format_score_html(item_id, None, None, "Loaded")
    return (str(glb_path) if glb_path.is_file() else None), code, status_html, item_id, gr.Tabs(selected="gen")


def _server_ok() -> str:
    try:
        with urllib.request.urlopen(f"{SERVER}/health", timeout=2) as r:
            return r.read().decode("utf-8", errors="replace").strip()
    except Exception as e:
        return f"DOWN ({e})"


def chat_reply(message: str, history: list):
    """Stream a chat reply from the local llama-server (OpenAI-compatible /v1/chat/completions)."""
    msgs = [{"role": "system", "content": "You are a helpful local assistant running on the user's CubicWave/sand3d workstation. Be clear and concise."}]
    # Gradio 6 history content is a list of text blocks from the browser, a plain string from the API.
    msgs += [{"role": h["role"], "content": h["content"] if isinstance(h["content"], str) else
              "".join(b.get("text", "") for b in h["content"])} for h in history]
    msgs.append({"role": "user", "content": message})
    payload = {"messages": msgs, "temperature": 0.4, "max_tokens": 2048, "stream": True,
               "chat_template_kwargs": {"enable_thinking": False}}
    req = urllib.request.Request(f"{SERVER}/v1/chat/completions", data=json.dumps(payload).encode("utf-8"),
                                 headers={"Content-Type": "application/json"})
    text = ""
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            for line in r:
                if line.startswith(b"data: {"):
                    choices = json.loads(line[6:]).get("choices") or [{}]
                    text += choices[0].get("delta", {}).get("content") or ""
                    if text:
                        yield text
        if not text:
            yield "(empty response)"
    except Exception as e:
        yield f"{text}\n\n(chat error: {e}. Is llama-server running on {SERVER}?)"


def start_batch():
    global _batch_proc
    if _batch_proc is not None and _batch_proc.poll() is None:
        return f"Already running (PID {_batch_proc.pid})"
    logf = WISHLIST_LOG.open("a", encoding="utf-8")
    _batch_proc = subprocess.Popen(
        [sys.executable, "-u", str(ROOT / "tools" / "run_wishlist.py")],
        cwd=str(ROOT), stdout=logf, stderr=subprocess.STDOUT,
        env=os.environ.copy(),
    )
    return f"Started run_wishlist.py (PID {_batch_proc.pid})"


def stop_batch():
    global _batch_proc
    if _batch_proc is not None and _batch_proc.poll() is None:
        _batch_proc.terminate()
        return f"Terminated PID {_batch_proc.pid}"
    return "No app-managed batch process running (if started externally, stop it in its terminal)"


def batch_status():
    lines = WISHLIST_RES.read_text(encoding="utf-8").splitlines() if WISHLIST_RES.is_file() else []
    rows = [json.loads(l) for l in lines if l.strip()]
    n = len(rows)
    technical_pass = sum(1 for r in rows if r.get("reward", 0) >= 0.85)
    zeros = sum(1 for r in rows if r.get("reward", 0) == 0)
    mean = sum(r.get("reward", 0) for r in rows) / n if n else 0.0
    srv = _server_ok()

    log_lines = WISHLIST_LOG.read_text(encoding="utf-8", errors="replace").splitlines() if WISHLIST_LOG.is_file() else []
    cur, total, secs = 0, 3453, []
    for ln in log_lines[-100:]:
        m = re.search(r"(\d+)/(\d+)\s+\S+:\s+[\d.]+\s+\((\d+)s\)", ln)
        if m:
            cur, total = int(m.group(1)), int(m.group(2))
            secs.append(int(m.group(3)))
    age = (time.time() - WISHLIST_LOG.stat().st_mtime) if WISHLIST_LOG.is_file() else 9999
    if _batch_proc and _batch_proc.poll() is None:
        proc_s = f"RUNNING (app-PID={_batch_proc.pid})"
    elif age < 90:
        proc_s = f"RUNNING (external, {age:.0f}s ago)"
    else:
        proc_s = f"IDLE (last log {age:.0f}s ago)"

    pct = (100.0 * cur / total) if total else 0.0
    avg_s = sum(secs[-20:]) / len(secs[-20:]) if secs else 0.0
    eta_m = ((total - cur) * avg_s / 60.0) if (avg_s and total > cur) else 0.0
    eta_s = f"ETA {eta_m/60:.1f}h ({avg_s:.1f}s/item)" if eta_m >= 60 else (f"ETA {eta_m:.0f}m ({avg_s:.1f}s/item)" if eta_m else "ETA --")
    prog_html = (
        f"<div style='display:flex;justify-content:space-between;font-size:13px;font-weight:600;margin-bottom:4px;'>"
        f"<span>{proc_s} — {cur}/{total} ({pct:.1f}%)</span><span>{eta_s}</span></div>"
        f"<div class='prog-outer'><div class='prog-inner' style='width:{min(pct, 100.0):.1f}%'></div></div>"
    )
    summary = f"server={srv} | results={n} | technical_pass(>=0.85)={technical_pass} ({(100*technical_pass/n if n else 0):.1f}%) | zeros={zeros} | mean={mean:.3f} | human keep is separate"
    tail = "\n".join(log_lines[-15:]) if log_lines else "(no log)"
    return prog_html, summary, tail


init_glb, init_code, init_status, init_pid = _initial_state()

with gr.Blocks(title="sand3d studio", fill_width=True, analytics_enabled=False) as demo:
    with gr.Tabs() as tabs:
        with gr.Tab("Request", id="gen"):
            prompt = gr.Textbox(label="What should it make?", lines=3, max_lines=8, info="Include the size, like 900x400x750 mm, to have it checked.",
                                placeholder="900x400x750 mm pine workbench, four legs, lower shelf")
            with gr.Row():
                go = gr.Button("Make it", variant="primary", scale=2)
                again = gr.Button("Another take", scale=1)
            gr.Examples(EXAMPLES, prompt, label="Examples", example_labels=["Workbench", "Clock", "Bar stool"])
            model = gr.Model3D(label="Drag to rotate", value=init_glb, height="45vh", clear_color=(0.1, 0.1, 0.1, 1))
            status = gr.HTML(value=init_status)
            pid = gr.State(init_pid)
            note = gr.Textbox(label="Note (optional)", lines=1, placeholder="What's good or wrong with it?")
            with gr.Row(elem_classes="thumb"):
                up, down = gr.Button("👍", min_width=120), gr.Button("👎", min_width=120)
            msg = gr.Markdown()
            with gr.Accordion("Size, triangle limit, randomness", open=False):
                with gr.Row():
                    w = gr.Number(label="W mm (0 = use prompt)", value=0, min_width=120)
                    d = gr.Number(label="D mm", value=0, min_width=120)
                    h = gr.Number(label="H mm", value=0, min_width=120)
                    tri = gr.Number(label="Max triangles", value=1200, min_width=120)
                temp = gr.Slider(0, 1, value=0.0, label="Randomness (0 = same result every time)")
            with gr.Accordion("Edit the code", open=False):
                code = gr.Code(language="python", label="sand3d program", value=init_code, lines=17)
                compile_btn = gr.Button("Build edited code")
            with gr.Accordion("Library and repair queue", open=False):
                triage_reason = gr.Textbox(label="Reason (optional)", lines=1)
                with gr.Row():
                    keep_btn = gr.Button("Keep in library", min_width=140)
                    repair_btn = gr.Button("Queue repair", min_width=140)
                    regenerate_btn = gr.Button("Queue regenerate", min_width=140)
                    untriaged_btn = gr.Button("Clear", min_width=140)
                with gr.Row():
                    related_scope = gr.Dropdown(["Same ID family", "Same category"], value="Same ID family", label="Related items")
                    related_find = gr.Button("Find related")
                related_assets = gr.CheckboxGroup(label="Select to queue", choices=[])
                related_queue = gr.Button("Queue selected for repair")
                with gr.Row():
                    q_id = gr.Textbox(label="Wishlist ID (optional)", placeholder="custom_clock_01")
                    q_btn = gr.Button("Add prompt to wishlist batch")
                with gr.Row():
                    export_btn = gr.Button("Export kept list")
                    manifest_download = gr.DownloadButton("Download kept list", value=None)
                triage_msg = gr.Textbox(label="Status", lines=1, interactive=False)
            made = [model, code, status, pid]
            go.click(generate, [prompt, w, d, h, tri, temp], made, scroll_to_output=True, show_progress="minimal", concurrency_id="llm")
            again.click(generate, [prompt, w, d, h, tri, gr.State(0.5)], made, scroll_to_output=True, show_progress="minimal", concurrency_id="llm")
            compile_btn.click(compile_code, [code, pid, prompt, w, d, h, tri], [model, status, pid], scroll_to_output=True)
            q_btn.click(queue_to_wishlist, [prompt, w, d, h, tri, q_id], status)
            up.click(lambda p, n: rate(p, "up", n), [pid, note], [msg, note])
            down.click(lambda p, n: rate(p, "down", n), [pid, note], [msg, note])
            keep_btn.click(lambda p, r: triage_asset(p, "keep", r), [pid, triage_reason], triage_msg)
            repair_btn.click(lambda p, r: triage_asset(p, "repair", r), [pid, triage_reason], triage_msg)
            regenerate_btn.click(lambda p, r: triage_asset(p, "regenerate", r), [pid, triage_reason], triage_msg)
            untriaged_btn.click(lambda p, r: triage_asset(p, "untriaged", r), [pid, triage_reason], triage_msg)
            related_find.click(find_related, [pid, related_scope], related_assets)
            related_queue.click(queue_related_repairs, [related_assets, triage_reason], triage_msg)
            export_btn.click(export_kept_library, None, manifest_download)

        with gr.Tab("Rate", id="rate") as rate_tab:
            r_pid, r_skipped = gr.State(""), gr.State([])
            r_img = gr.Image(show_label=False, height="45vh", interactive=False, buttons=["fullscreen"])
            with gr.Row(elem_classes="thumb"):
                r_down, r_skip, r_up = (gr.Button(x, min_width=90) for x in ("👎", "Skip", "👍"))
            r_info = gr.HTML()
            r_note = gr.Textbox(label="Note (optional, saved with your next thumb)", lines=1)
            rate_tab.select(next_unrated, r_skipped, [r_pid, r_img, r_info])
            for btn, rating in ((r_down, "down"), (r_skip, "skip"), (r_up, "up")):
                btn.click(rate_and_next, [r_pid, gr.State(rating), r_note, r_skipped], [r_pid, r_img, r_info, r_note, r_skipped], show_progress="minimal")

        with gr.Tab("Chat", id="chat"):
            gr.ChatInterface(fn=chat_reply, autofocus=False, concurrency_limit=1,
                             chatbot=gr.Chatbot(height="65vh", show_label=False, buttons=["copy", "copy_all"],  # no share button: it uploads
                                                 placeholder="Chat with the local sand3d model"),
                             textbox=gr.Textbox(placeholder="Message", container=False, scale=7, submit_btn=True, stop_btn=True))

        with gr.Tab("Browse", id="gal"):
            with gr.Row():
                g_search = gr.Textbox(label="Filter by ID/category", placeholder="clock, chair, lamp...", scale=2)
                g_triage = gr.Dropdown(["All", "Untriaged", "Keep", "Repair", "Regenerate"], value="All", label="Human triage", scale=1)
                g_sort = gr.Dropdown(["Newest", "Recently triaged", "Technical reward: High → Low", "Technical reward: Low → High", "Name A → Z"], value="Newest", label="Sort", scale=1)
                refresh_btn = gr.Button("Refresh", scale=1)
                render_btn = gr.Button("Render 24 More", variant="primary", scale=1)
            g_gal = gr.Gallery(value=get_gallery_items, label="Click a thumbnail to open it in Request, then rate it there", columns=[2, 3, 5], height="70vh", object_fit="contain", buttons=["fullscreen"])
            g_status = gr.Textbox(label="Gallery Status", lines=1)
            gallery_inputs = [g_search, g_sort, g_triage]
            g_search.change(get_gallery_items, gallery_inputs, g_gal)
            g_sort.change(get_gallery_items, gallery_inputs, g_gal)
            g_triage.change(get_gallery_items, gallery_inputs, g_gal)
            refresh_btn.click(lambda s, sb, tf: (get_gallery_items(s, sb, tf), f"Gallery: {len(get_gallery_items(s, sb, tf))} thumbnails"), gallery_inputs, [g_gal, g_status])
            render_btn.click(render_more_thumbs, gallery_inputs, [g_gal, g_status])
            g_gal.select(on_gallery_select, gallery_inputs, [model, code, status, pid, tabs])

        with gr.Tab("Batch", id="batch"):
            with gr.Row():
                b_start = gr.Button("Start Batch", variant="primary")
                b_stop = gr.Button("Stop Batch", variant="stop")
                b_btn = gr.Button("Refresh Status")
            b_prog = gr.HTML()
            b_sum = gr.Textbox(label="Summary", lines=1)
            b_log = gr.Textbox(label="D:\\AI\\wishlist_run.log (tail)", lines=16)
            b_start.click(start_batch, None, b_sum)
            b_stop.click(stop_batch, None, b_sum)
            b_btn.click(batch_status, None, [b_prog, b_sum, b_log])
            gr.Timer(5).tick(batch_status, None, [b_prog, b_sum, b_log])


if __name__ == "__main__":
    # Port 3141 is where the Cloudflare tunnel points. The login is required because Compile Edited Code
    # runs any Python it is given on this PC.
    _user, _, _password = os.environ.get("SAND3D_APP_AUTH", "").partition(":")
    if not (_user and _password):
        raise SystemExit('Set SAND3D_APP_AUTH="user:password" first; the app does not start without a login.')
    demo.launch(server_name=os.environ.get("SAND3D_APP_HOST", "127.0.0.1"), server_port=int(os.environ.get("SAND3D_APP_PORT", "3141")),
                auth=(_user, _password), css=STUDIO_CSS, footer_links=[])
