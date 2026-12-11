# sand3d v6 — Local Manual

Your fine-tuned model (`sand3d-v6-qwen4-sft-only`, Q4_K_M, 33 GB) runs on your PC.
It writes `sand3d` Python programs; those build into game-ready `.glb` files.

There are three pieces. Each one is a separate window/process.

| Piece | What it does | Address |
|---|---|---|
| **1. Model server** | Runs the model. The other two talk to it. | `http://127.0.0.1:8080` |
| **2. App** | Type a prompt, get a 3D model + score. | `http://127.0.0.1:7860` |
| **3. Wishlist batch** | Runs the model over all 3,599 items in `docs/metropolis-work-orders/mega_wishlist_queue.jsonl`. | log: `D:\AI\wishlist_run.log` |

The server must be running before 2 or 3 work. 2 and 3 can run at the same time (they take turns on the GPU).

---

## 1. Start the model server

```powershell
$env:PATH = "C:\Program Files\NVIDIA GPU Computing Toolkit\CUDA\v12.8\bin;$env:PATH"
D:\AI\llama-b13054-cuda12.4\llama-server.exe -m D:\AI\gguf\sand3d-v6-qwen4-sft-only-Q4_K_M.gguf `
  --load-mode none --lazy-mode off -ot "per_layer_token_embd=CPU" --cpu-moe -ngl 99 `
  -c 8192 -np 1 --host 127.0.0.1 --port 8080 --no-webui
```

- Uses ~32.6 GB RAM, ~4.9 GB VRAM, ~43–46 tok/s.
- Need RAM back? Swap `--lazy-mode off` for `--lazy-mode on`: ~20 GB RAM, ~42 tok/s.
- Ready when `http://127.0.0.1:8080/health` shows `{"status":"ok"}`.

## 2. Start the app

```powershell
cd D:\CubicWave
$env:UV_CACHE_DIR='D:\AI\caches\uv'; $env:HF_HOME='D:\AI\caches\huggingface'
uv run --with gradio --with "transformers>=5.26" --with torch --with xgrammar --with tiktoken --with sentencepiece --with protobuf --with datasets --with peft --with trl --with huggingface_hub python tools\sand3d_app.py
```

Open `http://127.0.0.1:7860`.

How to use it:
1. **Prompt** — describe the prop. Best results copy the wishlist style: size in mm, `material` names in backticks with hex colours, the parts, and "seated at z=0". Example:
   `Metric 800x800x1800 mm oak grandfather clock seated at z=0: `oak` (#5c3a21) case, `brass` (#d4a843) pendulum, `glass` (#cfe8f0) face.`
2. **W / D / H mm** — the target bounding box. The score checks the result against it.
3. **Tri budget** — max triangles. 1200 is a sane default for props.
4. **Temperature** — 0 = same output every time; 0.2–0.5 = variations. Hit Generate again for a different take.
5. **Generate** — ~15–25 s. You get the 3D preview (drag to rotate), the score, and the program.
6. **👍 / 👎** — saves your vote. This is human preference data for the next training round.

Where it saves: `renders/app_gallery/`
- `<id>.py` — the program, `<id>.glb` — the model
- `gallery.jsonl` — every generation with prompt, score, breakdown
- `votes.jsonl` — your 👍/👎

## 3. Start the wishlist batch

```powershell
cd D:\CubicWave
$env:UV_CACHE_DIR='D:\AI\caches\uv'; $env:HF_HOME='D:\AI\caches\huggingface'
uv run --with "transformers>=5.26" --with torch --with xgrammar --with tiktoken --with sentencepiece --with protobuf --with datasets --with peft --with trl --with huggingface_hub python -u tools\run_wishlist.py 2>&1 | Tee-Object -FilePath D:\AI\wishlist_run.log
```

- Skips the items already built in `out_sand3d_hf/`, so 3,454 items remain.
- ~18 s per item, ~17–19 h for everything. **Stop any time (Ctrl+C); it resumes where it left off.**
- `--limit 200` runs only 200 items. `--accept 0.9` raises the keep bar.

Outputs in `renders/wishlist_run/`:
- `results.jsonl` — every item: score, breakdown, reasons, the full model output
- `accepted/<id>.py` — programs scoring ≥ 0.85

Check progress:
```powershell
Get-Content D:\AI\wishlist_run.log -Tail 5
```

## 4. Re-roll the failed wishlist items (4070S background job)

The first pass gave each item one try at temperature 0. This gives every item that fails the fixed scorer
up to 4 sampled tries (temperature 0.5) and keeps the first that scores >= 0.85. Doors, windows, mirrors,
gates, hatches, shutters, portholes and garage items go first. Same model server as section 1.

```powershell
cd D:\CubicWave
$env:UV_CACHE_DIR='D:\AI\caches\uv'; $env:HF_HOME='D:\AI\caches\huggingface'
uv run --with "transformers>=5.26" --with torch --with xgrammar --with tiktoken --with sentencepiece --with protobuf --with datasets --with peft --with trl --with huggingface_hub python -u tools\retry_wishlist.py --only-openings 2>&1 | Tee-Object -FilePath D:\AI\retry_openings.log
```

- 110 openings items fail today; at ~20 s a try that is at most ~2.5 h. Drop `--only-openings` for all 2,359 (at most ~2 days; Ctrl+C any time, it resumes).
- Outputs in `renders/wishlist_retry/`: `attempts.jsonl` (every try), `accepted/<id>.py`, `rescore/fixed_scores.jsonl`.
- Fold the rescued ones into v7: `python tools\build_v7_rows.py --max-box-error 0.2 --also renders/wishlist_retry`.

---

## What the score means

The score runs from 0 to 1 and is the same scorer used in training (`tools/grpo_reward_v6.py`). It is the sum of five parts:

| Part | Max | Checks |
|---|---|---|
| s1 exec + materials | 0.15 | Program runs in Blender; parts have materials |
| s2 floor + dims | 0.20 | Sits on z=0; bounding box matches W/D/H |
| s3 connectivity | 0.25 | Parts touch; no z-fighting overlaps |
| s4 joints + KHR | 0.15 | Required joints exist; glTF export valid |
| s5 structure | 0.25 | Real shape detail, not a solid brick; within tri budget |

- **0** = the program crashed. Usually a `sand3d` API mistake.
- **≥ 0.85** = kept.
- The score checks rules, not looks. **Open accepted `.glb` files and look at them** before trusting them.

## Honest numbers (first 108 wishlist items)

| Score | Items |
|---|---|
| ≥ 0.85 (kept) | 71 (66%) |
| 0.70–0.85 | 26 (24%) |
| 0.01–0.70 | 5 (5%) |
| 0 (crash) | 6 (6%) |

Mean is 0.832. It is **not** half failing: 2 in 3 are kept, 1 in 17 crashes.
Known weak spot: doors, windows and mirrors come out as solid slabs with no cut-out openings.

## Turning outputs into v7 training data

1. Build each kept program with the gate (AGENTS.md rule): copy it to `sand3d/programs/<id>.py`, register it in `sand3d/queue.json`, then run
   `.venv-sand3d\Scripts\python.exe sand3d\build_and_check.py --only <id>` and check it exits 0.
2. Look at the `.glb`. Drop anything ugly.
3. Rows that pass become v7 SFT examples. The 0-score and < 0.7 items become RL prompts aimed at the failures.
