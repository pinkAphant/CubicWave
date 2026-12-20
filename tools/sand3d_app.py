#!/usr/bin/env python3
"""Local Gradio app: prompt -> local sand3d v6 model (llama-server) -> build GLB -> reward score -> 3D preview.
Compact studio layout with 540px 3D viewport, live metric pills, filtered Gallery -> Generate auto-switch,
and live Batch telemetry with progress bar, ETA, and 5s auto-refresh.

  uv run --with gradio --with "transformers>=5.26" --with torch --with xgrammar --with tiktoken --with sentencepiece \
     --with protobuf --with datasets --with peft --with trl --with huggingface_hub python tools/sand3d_app.py

Or one command that also starts the model server: powershell -ExecutionPolicy Bypass -File tools\\sand3d_app.ps1
"""
from __future__ import annotations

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
import sand3d_triage as triage  # noqa: E402
from transformers import AutoTokenizer  # noqa: E402

SERVER = "http://127.0.0.1:8080"
GALLERY = ROOT / "renders" / "app_gallery"
WISHLIST_ACC = ROOT / "renders" / "wishlist_run" / "accepted"
WISHLIST_PREV = ROOT / "renders" / "wishlist_run" / "previews"
WISHLIST_RES = ROOT / "renders" / "wishlist_run" / "results.jsonl"
WISHLIST_QUEUE = ROOT / "docs" / "metropolis-work-orders" / "mega_wishlist_queue.jsonl"
WISHLIST_LOG = Path(r"D:\AI\wishlist_run.log")
TRIAGE_LOG = GALLERY / "human_triage.jsonl"
KEPT_MANIFEST = GALLERY / "human_kept_library.json"
GALLERY.mkdir(parents=True, exist_ok=True)
WISHLIST_PREV.mkdir(parents=True, exist_ok=True)
PY = str(ROOT / ".venv-sand3d" / "Scripts" / "python.exe")
grpo_mod = __import__("grpo_reward_v6")
tok = AutoTokenizer.from_pretrained(str(bench.DEFAULT_TOKENIZER), trust_remote_code=True)

_batch_proc: subprocess.Popen | None = None

DEFAULT_PROMPT = (
    "Weathered oak grandfather clock seated at z=0: `oak` (#5c3a21) tall stepped case with plinth base and arched bonnet, "
    "`brass` (#d4a843) pendulum bob, weights, and bezel, `glass` (#cfe8f0) dial door. "
    "Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."
)

BUILD = """
import importlib.util, sys
sys.path.insert(0, sys.argv[3]); sys.path.insert(0, sys.argv[4])
from export_khr import export_piece
spec = importlib.util.spec_from_file_location("piece", sys.argv[1]); m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
export_piece(m.build(), sys.argv[2], getattr(m, "PIECE_META", None))
"""

STUDIO_CSS = """
.gradio-container { max-width: 100% !important; padding: 8px 14px !important; }
.pill-wrap { display: flex; flex-wrap: wrap; gap: 6px; align-items: center; padding: 6px 0; }
.pill { display: inline-flex; align-items: center; gap: 4px; padding: 3px 9px; border-radius: 999px;
        font-size: 12px; font-weight: 600; background: #1f2937; color: #e5e7eb; border: 1px solid #374151; }
.pill-ok { background: #064e3b; color: #a7f3d0; border-color: #059669; }
.pill-warn { background: #78350f; color: #fde68a; border-color: #d97706; }
.pill-bad { background: #7f1d1d; color: #fecaca; border-color: #dc2626; }
.prog-outer { width: 100%; height: 14px; background: #1f2937; border-radius: 999px; overflow: hidden; border: 1px solid #374151; }
.prog-inner { height: 100%; background: linear-gradient(90deg, #f97316, #22c55e); transition: width 0.3s ease; }
"""


def _build_glb(py_path: Path, glb_path: Path) -> str | None:
    p = subprocess.run([PY, "-c", BUILD, str(py_path), str(glb_path), str(ROOT / "sand3d"), str(ROOT)],
                       capture_output=True, text=True, timeout=60)
    return None if glb_path.is_file() else (p.stderr or p.stdout)[-600:]


def _format_score_html(pid: str, reward: float | None, breakdown: dict | None, meta: str = "", err: str | None = None) -> str:
    if reward is None:
        return f"<div class='pill-wrap'><span class='pill'>{pid or 'Ready'}</span><span class='pill'>{meta}</span></div>"
    pills = [f"<span class='pill'>technical reward {reward:.3f}</span>"]
    if pid:
        pills.append(f"<span class='pill'>{pid}</span>")
    if meta:
        pills.append(f"<span class='pill'>{meta}</span>")
    for k, v in (breakdown or {}).items():
        if isinstance(v, (int, float)):
            cls = "pill-ok" if v >= 0.99 else ("pill-warn" if v > 0 else "pill-bad")
            pills.append(f"<span class='pill {cls}'>{k}: {v:.2f}</span>")
        else:
            pills.append(f"<span class='pill'>{k}: {v}</span>")
    html = f"<div class='pill-wrap'>{''.join(pills)}</div>"
    if err:
        html += f"<pre style='color:#fca5a5;font-size:11px;margin:4px 0 0;white-space:pre-wrap;'>{err}</pre>"
    return html


def _score_code_for_ui(pid: str, code: str, prompt: str = DEFAULT_PROMPT, w: float = 500, d: float = 320, h: float = 1950, tri: int = 1200) -> dict:
    dims = sorted([w, d, h]) if all((w, d, h)) else None
    r = {"id": pid, "prompt": prompt, "dims_mm": dims, "joints": [], "tri_budget": int(tri) or None}
    ex = trainer_mod.format_grpo_example(tok, r)
    return bench.score_with_breakdown(trainer_mod, grpo_mod, code, ex)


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
            return str(g), code, _format_score_html(g.stem, meta.get("reward", 0.0), meta.get("breakdown"), dim_s), g.stem
        if code:
            sc = _score_code_for_ui(g.stem, code)
            return str(g), code, _format_score_html(g.stem, sc["reward"], sc["breakdown"], "startup"), g.stem
        return str(g), code, _format_score_html(g.stem, None, None, f"Loaded {g.name}"), g.stem
    return None, "", _format_score_html("", None, None, "Ready"), ""


def generate(prompt: str, w: float, d: float, h: float, tri_budget: int, temperature: float):
    pid = "app_" + uuid.uuid4().hex[:8]
    dims = sorted([w, d, h]) if all((w, d, h)) else None
    r = {"id": pid, "prompt": prompt, "dims_mm": dims, "joints": [], "tri_budget": int(tri_budget) or None}
    ex = trainer_mod.format_grpo_example(tok, r)
    t0 = time.time()
    resp = bench._post(f"{SERVER}/completion", {"prompt": ex["prompt"], "n_predict": 1536, "temperature": temperature,
                                                "seed": int(time.time()) % 100000, "cache_prompt": False}, timeout=300)
    code = trainer_mod.extract_python_code(resp.get("content", ""))
    sc = bench.score_with_breakdown(trainer_mod, grpo_mod, code, ex)
    py_path, glb_path = GALLERY / f"{pid}.py", GALLERY / f"{pid}.glb"
    py_path.write_text(code, encoding="utf-8")
    err = _build_glb(py_path, glb_path)
    glb = str(glb_path) if glb_path.is_file() else None
    meta_s = f"{resp.get('tokens_predicted')} tok • {time.time()-t0:.0f}s"
    status_html = _format_score_html(pid, sc["reward"], sc["breakdown"], meta_s, f"GLB build failed:\n{err}" if err else None)
    with (GALLERY / "gallery.jsonl").open("a", encoding="utf-8") as f:
        f.write(json.dumps({"id": pid, "prompt": prompt, "dims_mm": dims, "reward": sc["reward"], "breakdown": sc["breakdown"],
                            "reasons": sc["reasons"], "glb": bool(glb), "vote": None, "code": code}) + "\n")
    return glb, code, status_html, pid


def compile_code(code: str, prompt: str, w: float, d: float, h: float, tri_budget: int):
    pid = "edit_" + uuid.uuid4().hex[:8]
    t0 = time.time()
    sc = _score_code_for_ui(pid, code, prompt, w, d, h, int(tri_budget) or 1200)
    py_path, glb_path = GALLERY / f"{pid}.py", GALLERY / f"{pid}.glb"
    py_path.write_text(code, encoding="utf-8")
    err = _build_glb(py_path, glb_path)
    glb = str(glb_path) if glb_path.is_file() else None
    status_html = _format_score_html(pid, sc["reward"], sc["breakdown"], f"bpy-only • {time.time()-t0:.1f}s",
                                     f"GLB build failed:\n{err}" if err else None)
    return glb, status_html, pid


def queue_to_wishlist(prompt: str, w: float, d: float, h: float, tri_budget: int, item_id: str):
    pid = (item_id or "").strip() or ("custom_" + uuid.uuid4().hex[:8])
    dims = sorted([int(w), int(d), int(h)]) if all((w, d, h)) else [1000, 1000, 1000]
    row = {"id": pid, "category": "custom", "placement_class": "metric", "room_roles": [],
           "mount_surface": "floor", "dims_mm": dims, "joints": [], "tri_budget": int(tri_budget) or 1200,
           "tier": "custom", "prompt": prompt}
    with WISHLIST_QUEUE.open("a", encoding="utf-8") as f:
        f.write(json.dumps(row) + "\n")
    return _format_score_html(pid, None, None, f"Added to {WISHLIST_QUEUE.name}")


def vote(pid: str, v: str):
    if pid:
        with (GALLERY / "votes.jsonl").open("a", encoding="utf-8") as f:
            f.write(json.dumps({"id": pid, "vote": v}) + "\n")
    return f"saved {v} for {pid}"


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
        status_html = _format_score_html(item_id, meta.get("reward", 0.0), meta.get("breakdown"), "wishlist")
    elif code:
        sc = _score_code_for_ui(item_id, code)
        status_html = _format_score_html(item_id, sc["reward"], sc["breakdown"], "wishlist")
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
    """Simple chat passthrough to the local llama-server (OpenAI-compatible /v1/chat/completions)."""
    msgs = [{"role": "system", "content": "You are a helpful local assistant running on the user's CubicWave/sand3d workstation. Be clear and concise."}]
    for h in (history or []):
        if isinstance(h, dict):
            role, content = h.get("role"), h.get("content")
            if role in ("user", "assistant") and isinstance(content, str):
                msgs.append({"role": role, "content": content})
        elif isinstance(h, (list, tuple)) and len(h) == 2:
            u, a = h
            if u:
                msgs.append({"role": "user", "content": str(u)})
            if a:
                msgs.append({"role": "assistant", "content": str(a)})
    msgs.append({"role": "user", "content": message})
    payload = {"model": "local", "messages": msgs, "temperature": 0.4, "max_tokens": 1024, "stream": False}
    try:
        req = urllib.request.Request(
            f"{SERVER}/v1/chat/completions",
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=300) as r:
            data = json.loads(r.read().decode("utf-8", errors="replace"))
        return (data.get("choices") or [{}])[0].get("message", {}).get("content", "").strip() or "(empty response)"
    except Exception as e:
        return f"(chat error: {e}. Is llama-server running on {SERVER}?)"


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

with gr.Blocks(title="sand3d local", fill_width=True, css=STUDIO_CSS) as demo:
    gr.Markdown("### sand3d v6 — local studio")
    with gr.Tabs() as tabs:
        with gr.Tab("Generate", id="gen"):
            with gr.Row():
                with gr.Column(scale=1):
                    prompt = gr.Textbox(label="Prompt (W/D/H injected automatically)", lines=2, value=DEFAULT_PROMPT)
                    with gr.Row():
                        w = gr.Number(label="W mm", value=500, scale=1)
                        d = gr.Number(label="D mm", value=320, scale=1)
                        h = gr.Number(label="H mm", value=1950, scale=1)
                        tri = gr.Number(label="Tri budget", value=1200, scale=1)
                        temp = gr.Slider(0, 1, value=0.0, label="Temp", scale=2)
                    with gr.Row():
                        go = gr.Button("Generate", variant="primary")
                        compile_btn = gr.Button("Compile Edited Code (bpy only)")
                    with gr.Row():
                        q_id = gr.Textbox(label="Optional Wishlist ID", placeholder="custom_clock_01", scale=2)
                        q_btn = gr.Button("Add to Wishlist Queue", scale=1)
                    code = gr.Code(language="python", label="sand3d program", value=init_code, lines=17)
                with gr.Column(scale=1):
                    model = gr.Model3D(label="Preview", value=init_glb, height=540, clear_color=(0.1, 0.1, 0.1, 1))
                    status = gr.HTML(value=init_status)
                    pid = gr.State(init_pid)
                    with gr.Row():
                        up, down = gr.Button("👍"), gr.Button("👎")
                    msg = gr.Markdown()
                    gr.Markdown("**Human triage** — independent of technical reward; originals are never overwritten.")
                    triage_reason = gr.Textbox(label="Optional human reason", lines=1, placeholder="Why keep, repair, or regenerate?")
                    with gr.Row():
                        keep_btn = gr.Button("Keep", variant="primary")
                        repair_btn = gr.Button("Queue Repair")
                        regenerate_btn = gr.Button("Queue Regenerate")
                        untriaged_btn = gr.Button("Untriaged")
                    triage_msg = gr.Textbox(label="Triage Status", lines=1)
                    with gr.Accordion("Related-asset repair queue", open=False):
                        with gr.Row():
                            related_scope = gr.Dropdown(["Same ID family", "Same category"], value="Same ID family", label="Relationship")
                            related_find = gr.Button("Find Related")
                        related_assets = gr.CheckboxGroup(label="Related assets (select to queue)", choices=[])
                        related_queue = gr.Button("Queue Selected for Repair")
                    with gr.Row():
                        export_btn = gr.Button("Export Human-Kept Manifest")
                        manifest_download = gr.DownloadButton("Download Manifest", value=None)
            go.click(generate, [prompt, w, d, h, tri, temp], [model, code, status, pid])
            compile_btn.click(compile_code, [code, prompt, w, d, h, tri], [model, status, pid])
            q_btn.click(queue_to_wishlist, [prompt, w, d, h, tri, q_id], status)
            up.click(lambda p: vote(p, "up"), pid, msg)
            down.click(lambda p: vote(p, "down"), pid, msg)
            keep_btn.click(lambda p, r: triage_asset(p, "keep", r), [pid, triage_reason], triage_msg)
            repair_btn.click(lambda p, r: triage_asset(p, "repair", r), [pid, triage_reason], triage_msg)
            regenerate_btn.click(lambda p, r: triage_asset(p, "regenerate", r), [pid, triage_reason], triage_msg)
            untriaged_btn.click(lambda p, r: triage_asset(p, "untriaged", r), [pid, triage_reason], triage_msg)
            related_find.click(find_related, [pid, related_scope], related_assets)
            related_queue.click(queue_related_repairs, [related_assets, triage_reason], triage_msg)
            export_btn.click(export_kept_library, None, manifest_download)

        with gr.Tab("Gallery (Wishlist + App)", id="gal"):
            with gr.Row():
                g_search = gr.Textbox(label="Filter by ID/category", placeholder="clock, chair, lamp...", scale=2)
                g_triage = gr.Dropdown(["All", "Untriaged", "Keep", "Repair", "Regenerate"], value="All", label="Human triage", scale=1)
                g_sort = gr.Dropdown(["Newest", "Recently triaged", "Technical reward: High → Low", "Technical reward: Low → High", "Name A → Z"], value="Newest", label="Sort", scale=1)
                refresh_btn = gr.Button("Refresh", scale=1)
                render_btn = gr.Button("Render 24 More", variant="primary", scale=1)
            g_gal = gr.Gallery(value=get_gallery_items(), label="Click a thumbnail to open editable source in Generate", columns=6, height=560, object_fit="contain")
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

        with gr.Tab("Chat", id="chat"):
            gr.Markdown("Chat with the local model (llama-server on `127.0.0.1:8080`). Handy on the road via your tunnel.")
            gr.ChatInterface(fn=chat_reply, title=None)

if __name__ == "__main__":
    # Port 3141 is where the Cloudflare tunnel points. SAND3D_APP_AUTH="user:password" adds a login page,
    # because Compile Edited Code runs any Python it is given on this PC.
    _auth = os.environ.get("SAND3D_APP_AUTH")
    demo.launch(server_name="127.0.0.1", server_port=int(os.environ.get("SAND3D_APP_PORT", "3141")),
                auth=tuple(_auth.split(":", 1)) if _auth else None)
