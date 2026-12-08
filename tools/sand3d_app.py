#!/usr/bin/env python3
"""Local Gradio app: prompt -> local sand3d v6 model (llama-server) -> build GLB -> reward score -> 3D preview.
Every generation is appended to renders/app_gallery/gallery.jsonl (+ .py/.glb) so the dataset grows organically.

  uv run --with gradio --with "transformers>=5.26" --with torch --with xgrammar --with tiktoken --with sentencepiece \
     --with protobuf --with datasets --with peft --with trl --with huggingface_hub python tools/sand3d_app.py
"""
from __future__ import annotations

import json
import subprocess
import sys
import time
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
GALLERY.mkdir(parents=True, exist_ok=True)
PY = str(ROOT / ".venv-sand3d" / "Scripts" / "python.exe")
grpo_mod = __import__("grpo_reward_v6")
tok = AutoTokenizer.from_pretrained(str(bench.DEFAULT_TOKENIZER), trust_remote_code=True)

BUILD = """
import importlib.util, sys
sys.path.insert(0, sys.argv[3]); sys.path.insert(0, sys.argv[4])
from export_khr import export_piece
spec = importlib.util.spec_from_file_location("piece", sys.argv[1]); m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
export_piece(m.build(), sys.argv[2], getattr(m, "PIECE_META", None))
"""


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
    p = subprocess.run([PY, "-c", BUILD, str(py_path), str(glb_path), str(ROOT / "sand3d"), str(ROOT)],
                       capture_output=True, text=True, timeout=60)
    glb = str(glb_path) if glb_path.is_file() else None
    status = f"reward {sc['reward']:.3f} | {resp.get('tokens_predicted')} tok | {time.time()-t0:.0f}s"
    if not glb:
        status += "\nGLB build failed:\n" + (p.stderr or p.stdout)[-600:]
    with (GALLERY / "gallery.jsonl").open("a", encoding="utf-8") as f:
        f.write(json.dumps({"id": pid, "prompt": prompt, "dims_mm": dims, "reward": sc["reward"], "breakdown": sc["breakdown"],
                            "reasons": sc["reasons"], "glb": bool(glb), "vote": None, "code": code}) + "\n")
    return glb, code, status + "\n" + json.dumps(sc["breakdown"]), pid


def vote(pid: str, v: str):
    if pid:
        with (GALLERY / "votes.jsonl").open("a", encoding="utf-8") as f:
            f.write(json.dumps({"id": pid, "vote": v}) + "\n")
    return f"saved {v}"


with gr.Blocks(title="sand3d local") as demo:
    gr.Markdown("# sand3d v6 — local\nDescribe a game prop. Model runs on your own GPU.")
    prompt = gr.Textbox(label="Prompt", lines=3, value="Metric 800x800x1800 mm weathered oak grandfather clock seated at z=0: `oak` case, `brass` pendulum, `glass` face.")
    with gr.Row():
        w, d, h = (gr.Number(label=n, value=v) for n, v in (("W mm", 800), ("D mm", 800), ("H mm", 1800)))
        tri = gr.Number(label="Tri budget", value=1200)
        temp = gr.Slider(0, 1, value=0.2, label="Temperature")
    go = gr.Button("Generate", variant="primary")
    model = gr.Model3D(label="Preview", clear_color=(0.1, 0.1, 0.1, 1))
    status = gr.Textbox(label="Score", lines=3)
    code = gr.Code(language="python", label="sand3d program")
    pid = gr.State("")
    with gr.Row():
        up, down = gr.Button("👍"), gr.Button("👎")
    msg = gr.Markdown()
    go.click(generate, [prompt, w, d, h, tri, temp], [model, code, status, pid])
    up.click(lambda p: vote(p, "up"), pid, msg)
    down.click(lambda p: vote(p, "down"), pid, msg)

if __name__ == "__main__":
    demo.launch(server_name="127.0.0.1", server_port=7860)
