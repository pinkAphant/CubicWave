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
from transformers import AutoTokenizer  # noqa: E402

SERVER = "http://127.0.0.1:8080"
GALLERY = ROOT / "renders" / "app_gallery"
WISHLIST_ACC = ROOT / "renders" / "wishlist_run" / "accepted"
WISHLIST_PREV = ROOT / "renders" / "wishlist_run" / "previews"
WISHLIST_RES = ROOT / "renders" / "wishlist_run" / "results.jsonl"
WISHLIST_QUEUE = ROOT / "docs" / "metropolis-work-orders" / "mega_wishlist_queue.jsonl"
WISHLIST_LOG = Path(r"D:\AI\wishlist_run.log")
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
    r_cls = "pill-ok" if reward >= 0.85 else ("pill-warn" if reward >= 0.5 else "pill-bad")
    pills = [f"<span class='pill {r_cls}'>reward {reward:.3f}</span>"]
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


def get_gallery_items(search: str = "", sort_by: str = "Newest"):
    meta = _load_gallery_meta()
    imgs = [p for p in WISHLIST_PREV.glob("*.png") if p.name != "contact_sheet.png"]
    q = (search or "").strip().lower()
    if q:
        imgs = [p for p in imgs if q in p.stem.lower()]
    if sort_by == "Score: High → Low":
        imgs.sort(key=lambda p: meta.get(p.stem, {}).get("reward", -1.0), reverse=True)
    elif sort_by == "Score: Low → High":
        imgs.sort(key=lambda p: meta.get(p.stem, {}).get("reward", 99.0))
    elif sort_by == "Name A → Z":
        imgs.sort(key=lambda p: p.stem.lower())
    else:
        imgs.sort(key=lambda p: p.stat().st_mtime, reverse=True)
    return [(str(p), f"{p.stem} ({meta[p.stem]['reward']:.2f})" if p.stem in meta and "reward" in meta[p.stem] else p.stem)
            for p in imgs]


def render_more_thumbs(search: str, sort_by: str):
    rendered = {p.stem for p in WISHLIST_PREV.glob("*.png")}
    todo = [p for p in sorted(WISHLIST_ACC.glob("*.py")) if p.stem not in rendered][:24] if WISHLIST_ACC.is_dir() else []
    if todo:
        n_total = len(rendered) + len(todo)
        subprocess.run([PY, str(ROOT / "tools" / "render_wishlist_sheet.py"), str(n_total)],
                       cwd=str(ROOT), capture_output=True, text=True, timeout=180)
    items = get_gallery_items(search, sort_by)
    return items, f"Gallery: {len(items)} thumbnails"


def on_gallery_select(evt: gr.SelectData, search: str, sort_by: str):
    items = get_gallery_items(search, sort_by)
    if evt.index >= len(items):
        return None, "", _format_score_html("", None, None, "Invalid selection"), "", gr.Tabs(selected="gen")
    label = items[evt.index][1]
    item_id = label.split(" (")[0]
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
    kept = sum(1 for r in rows if r.get("reward", 0) >= 0.85)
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
    summary = f"server={srv} | results={n} | accepted(>=0.85)={kept} ({(100*kept/n if n else 0):.1f}%) | zeros={zeros} | mean={mean:.3f}"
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
            go.click(generate, [prompt, w, d, h, tri, temp], [model, code, status, pid])
            compile_btn.click(compile_code, [code, prompt, w, d, h, tri], [model, status, pid])
            q_btn.click(queue_to_wishlist, [prompt, w, d, h, tri, q_id], status)
            up.click(lambda p: vote(p, "up"), pid, msg)
            down.click(lambda p: vote(p, "down"), pid, msg)

        with gr.Tab("Gallery (Wishlist + App)", id="gal"):
            with gr.Row():
                g_search = gr.Textbox(label="Filter by ID", placeholder="clock, chair, lamp...", scale=2)
                g_sort = gr.Dropdown(["Newest", "Score: High → Low", "Score: Low → High", "Name A → Z"], value="Newest", label="Sort", scale=1)
                refresh_btn = gr.Button("Refresh", scale=1)
                render_btn = gr.Button("Render 24 More", variant="primary", scale=1)
            g_gal = gr.Gallery(value=get_gallery_items(), label="Click any thumbnail to open in Generate", columns=6, height=560, object_fit="contain")
            g_status = gr.Textbox(label="Gallery Status", lines=1)
            g_search.change(get_gallery_items, [g_search, g_sort], g_gal)
            g_sort.change(get_gallery_items, [g_search, g_sort], g_gal)
            refresh_btn.click(lambda s, sb: (get_gallery_items(s, sb), f"Gallery: {len(get_gallery_items(s, sb))} thumbnails"), [g_search, g_sort], [g_gal, g_status])
            render_btn.click(render_more_thumbs, [g_search, g_sort], [g_gal, g_status])
            g_gal.select(on_gallery_select, [g_search, g_sort], [model, code, status, pid, tabs])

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
    # Port 3141 is where the Cloudflare tunnel points. SAND3D_APP_AUTH="user:password" adds a login page,
    # because Compile Edited Code runs any Python it is given on this PC.
    _auth = os.environ.get("SAND3D_APP_AUTH")
    demo.launch(server_name="127.0.0.1", server_port=int(os.environ.get("SAND3D_APP_PORT", "3141")),
                auth=tuple(_auth.split(":", 1)) if _auth else None)
