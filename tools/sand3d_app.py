#!/usr/bin/env python3
"""Local Gradio app: prompt -> local sand3d v6 model (llama-server) -> build GLB -> reward score -> 3D preview.
Includes 2-column Generate tab (with bpy-only Compile Edited Code), visual Gallery tab, and Batch tab.

  uv run --with gradio --with "transformers>=5.26" --with torch --with xgrammar --with tiktoken --with sentencepiece \
     --with protobuf --with datasets --with peft --with trl --with huggingface_hub python tools/sand3d_app.py
"""
from __future__ import annotations

import json
import os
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


def _build_glb(py_path: Path, glb_path: Path) -> str | None:
    p = subprocess.run([PY, "-c", BUILD, str(py_path), str(glb_path), str(ROOT / "sand3d"), str(ROOT)],
                       capture_output=True, text=True, timeout=60)
    return None if glb_path.is_file() else (p.stderr or p.stdout)[-600:]


def _initial_state():
    glbs = sorted(GALLERY.glob("*.glb"), key=lambda p: p.stat().st_mtime, reverse=True)
    if glbs:
        g = glbs[0]
        py_p = GALLERY / f"{g.stem}.py"
        code = py_p.read_text(encoding="utf-8") if py_p.is_file() else ""
        return str(g), code, f"Loaded {g.name}", g.stem
    return None, "", "Ready", ""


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
    status = f"reward {sc['reward']:.3f} | {resp.get('tokens_predicted')} tok | {time.time()-t0:.0f}s\n{json.dumps(sc['breakdown'])}"
    if err:
        status += "\nGLB build failed:\n" + err
    with (GALLERY / "gallery.jsonl").open("a", encoding="utf-8") as f:
        f.write(json.dumps({"id": pid, "prompt": prompt, "dims_mm": dims, "reward": sc["reward"], "breakdown": sc["breakdown"],
                            "reasons": sc["reasons"], "glb": bool(glb), "vote": None, "code": code}) + "\n")
    return glb, code, status, pid


def compile_code(code: str, prompt: str, w: float, d: float, h: float, tri_budget: int):
    pid = "edit_" + uuid.uuid4().hex[:8]
    dims = sorted([w, d, h]) if all((w, d, h)) else None
    r = {"id": pid, "prompt": prompt, "dims_mm": dims, "joints": [], "tri_budget": int(tri_budget) or None}
    ex = trainer_mod.format_grpo_example(tok, r)
    t0 = time.time()
    sc = bench.score_with_breakdown(trainer_mod, grpo_mod, code, ex)
    py_path, glb_path = GALLERY / f"{pid}.py", GALLERY / f"{pid}.glb"
    py_path.write_text(code, encoding="utf-8")
    err = _build_glb(py_path, glb_path)
    glb = str(glb_path) if glb_path.is_file() else None
    status = f"bpy-only {sc['reward']:.3f} | {time.time()-t0:.1f}s\n{json.dumps(sc['breakdown'])}"
    if err:
        status += "\nGLB build failed:\n" + err
    return glb, status, pid


def queue_to_wishlist(prompt: str, w: float, d: float, h: float, tri_budget: int, item_id: str):
    pid = (item_id or "").strip() or ("custom_" + uuid.uuid4().hex[:8])
    dims = sorted([int(w), int(d), int(h)]) if all((w, d, h)) else [1000, 1000, 1000]
    row = {"id": pid, "category": "custom", "placement_class": "metric", "room_roles": [],
           "mount_surface": "floor", "dims_mm": dims, "joints": [], "tri_budget": int(tri_budget) or 1200,
           "tier": "custom", "prompt": prompt}
    with WISHLIST_QUEUE.open("a", encoding="utf-8") as f:
        f.write(json.dumps(row) + "\n")
    return f"Added `{pid}` to {WISHLIST_QUEUE.name}"


def vote(pid: str, v: str):
    if pid:
        with (GALLERY / "votes.jsonl").open("a", encoding="utf-8") as f:
            f.write(json.dumps({"id": pid, "vote": v}) + "\n")
    return f"saved {v} for {pid}"


def get_gallery_items():
    imgs = sorted((p for p in WISHLIST_PREV.glob("*.png") if p.name != "contact_sheet.png"),
                  key=lambda p: p.stat().st_mtime, reverse=True)
    return [(str(p), p.stem) for p in imgs]


def render_more_thumbs():
    rendered = {p.stem for p in WISHLIST_PREV.glob("*.png")}
    todo = [p for p in sorted(WISHLIST_ACC.glob("*.py")) if p.stem not in rendered][:24] if WISHLIST_ACC.is_dir() else []
    if todo:
        n_total = len(rendered) + len(todo)
        subprocess.run([PY, str(ROOT / "tools" / "render_wishlist_sheet.py"), str(n_total)],
                       cwd=str(ROOT), capture_output=True, text=True, timeout=180)
    items = get_gallery_items()
    return items, f"Gallery: {len(items)} thumbnails"


def on_gallery_select(evt: gr.SelectData):
    items = get_gallery_items()
    if evt.index >= len(items):
        return None, "", "Invalid selection", ""
    item_id = items[evt.index][1]
    py_path = WISHLIST_ACC / f"{item_id}.py"
    if not py_path.is_file():
        py_path = GALLERY / f"{item_id}.py"
    glb_path = GALLERY / f"{item_id}.glb"
    code = py_path.read_text(encoding="utf-8") if py_path.is_file() else ""
    if not glb_path.is_file() and py_path.is_file():
        err = _build_glb(py_path, glb_path)
        if err:
            return None, code, f"GLB build failed:\n{err}", item_id
    return (str(glb_path) if glb_path.is_file() else None), code, f"Loaded {item_id}", item_id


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
    proc_s = f"app-PID={_batch_proc.pid}" if (_batch_proc and _batch_proc.poll() is None) else "external/idle"
    summary = f"server={srv} | batch={proc_s} | done={n}  accepted(>=0.85)={kept} ({(100*kept/n if n else 0):.1f}%)  zeros={zeros}  mean={mean:.3f}"
    tail = "\n".join(WISHLIST_LOG.read_text(encoding="utf-8", errors="replace").splitlines()[-15:]) if WISHLIST_LOG.is_file() else "(no log)"
    return summary, tail


init_glb, init_code, init_status, init_pid = _initial_state()

with gr.Blocks(title="sand3d local") as demo:
    gr.Markdown("# sand3d v6 — local\nGenerate 3D props, edit & recompile in ~3s, browse visual thumbnails, or run the wishlist batch.")
    with gr.Tabs():
        with gr.Tab("Generate"):
            with gr.Row():
                with gr.Column(scale=1):
                    prompt = gr.Textbox(label="Prompt (W/D/H injected automatically)", lines=3, value=DEFAULT_PROMPT)
                    with gr.Row():
                        w, d, h = (gr.Number(label=n, value=v) for n, v in (("W mm", 500), ("D mm", 320), ("H mm", 1950)))
                        tri = gr.Number(label="Tri budget", value=1200)
                        temp = gr.Slider(0, 1, value=0.0, label="Temperature")
                    with gr.Row():
                        go = gr.Button("Generate", variant="primary")
                        compile_btn = gr.Button("Compile Edited Code (bpy only)")
                    with gr.Row():
                        q_id = gr.Textbox(label="Optional Wishlist ID", placeholder="custom_clock_01", scale=1)
                        q_btn = gr.Button("Add to Wishlist Queue")
                    code = gr.Code(language="python", label="sand3d program", value=init_code, lines=18)
                with gr.Column(scale=1):
                    model = gr.Model3D(label="Preview", value=init_glb, clear_color=(0.1, 0.1, 0.1, 1))
                    status = gr.Textbox(label="Score / Breakdown", value=init_status, lines=3)
                    pid = gr.State(init_pid)
                    with gr.Row():
                        up, down = gr.Button("👍"), gr.Button("👎")
                    msg = gr.Markdown()
            go.click(generate, [prompt, w, d, h, tri, temp], [model, code, status, pid])
            compile_btn.click(compile_code, [code, prompt, w, d, h, tri], [model, status, pid])
            q_btn.click(queue_to_wishlist, [prompt, w, d, h, tri, q_id], status)
            up.click(lambda p: vote(p, "up"), pid, msg)
            down.click(lambda p: vote(p, "down"), pid, msg)

        with gr.Tab("Gallery (Wishlist + App)"):
            with gr.Row():
                refresh_btn = gr.Button("Refresh Thumbnails")
                render_btn = gr.Button("Render 24 More Thumbnails", variant="primary")
            g_gal = gr.Gallery(value=get_gallery_items(), label="Click any thumbnail to load 3D", columns=6, height=480, object_fit="contain")
            g_status = gr.Textbox(label="Status", lines=1)
            g_model = gr.Model3D(label="3D Preview", clear_color=(0.1, 0.1, 0.1, 1))
            g_code = gr.Code(language="python", label="sand3d program")
            g_pid = gr.State("")
            with gr.Row():
                g_up, g_down = gr.Button("👍"), gr.Button("👎")
            g_msg = gr.Markdown()
            refresh_btn.click(lambda: (get_gallery_items(), f"Gallery: {len(get_gallery_items())} thumbnails"), None, [g_gal, g_status])
            render_btn.click(render_more_thumbs, None, [g_gal, g_status])
            g_gal.select(on_gallery_select, None, [g_model, g_code, g_status, g_pid])
            g_up.click(lambda p: vote(p, "up"), g_pid, g_msg)
            g_down.click(lambda p: vote(p, "down"), g_pid, g_msg)

        with gr.Tab("Batch"):
            with gr.Row():
                b_start = gr.Button("Start Batch", variant="primary")
                b_stop = gr.Button("Stop Batch", variant="stop")
                b_btn = gr.Button("Refresh Status")
            b_sum = gr.Textbox(label="Summary", lines=1)
            b_log = gr.Textbox(label="D:\\AI\\wishlist_run.log (tail)", lines=15)
            b_start.click(start_batch, None, b_sum)
            b_stop.click(stop_batch, None, b_sum)
            b_btn.click(batch_status, None, [b_sum, b_log])

if __name__ == "__main__":
    demo.launch(server_name="127.0.0.1", server_port=7860)
