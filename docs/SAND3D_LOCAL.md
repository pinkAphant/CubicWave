# sand3d v6 / v7 — Local Manual (Updated 2026-12-13)

Your fine-tuned model (`sand3d-v6-qwen4-sft-only`, `Qwen/Qwen4-35B-A3B` SFT-only Q4_K_M, ~33 GB — GRPO was discarded at `p = 0.87`) runs **100% locally** on your PC (`$0` API spend; Kimi Vivace is retired).
It writes `sand3d` Python programs; those build into game-ready Khronos-VALID `.glb` files.

There are three pieces. Each one is a separate window/process.

| Piece | What it does | Address |
|---|---|---|
| **1. Model server** | Runs `Qwen/Qwen4-35B-A3B` SFT-only. The other two talk to it. | `http://127.0.0.1:8080` |
| **2. App** | Type a prompt, get a 3D model + score + triage votes. | `http://192.168.0.171:3141` |
| **3. Wishlist / Retry batch** | Runs `tools/run_wishlist.py` or error-guided `tools/retry_wishlist.py` locally over queues. | log: `D:\AI\wishlist_run.log` |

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
$env:SAND3D_APP_AUTH = "nat:yourpassword"
powershell -ExecutionPolicy Bypass -File tools\sand3d_app.ps1
```

The launcher also starts the model server if it isn't up. The app needs the login and won't start without it.
Open `http://192.168.0.171:3141`, the address the Cloudflare tunnel sends traffic to (`-BindHost` and `-Port` change it).

How to use it:
1. **Prompt** — describe the prop. Best results copy the wishlist style: size in mm, `material` names in backticks with hex colours, the parts, and "seated at z=0". Example:
   `Metric 800x800x1800 mm oak grandfather clock seated at z=0: `oak` (#5c3a21) case, `brass` (#d4a843) pendulum, `glass` (#cfe8f0) face.`
2. **W / D / H mm** (under *Size, triangle limit, randomness*) — the target bounding box, checked by the score. Leave at 0 to use the `WxDxH mm` written in the prompt; with neither, size isn't checked.
3. **Max triangles** — max triangles. 1200 is a sane default for props.
4. **Randomness** — 0 = same output every time. **Another take** reruns the prompt at 0.5.
5. **Make it** — ~15–25 s. You get the 3D preview (drag to rotate), the score, any z-fight or dimension failure, and the program.
6. **👍 / 👎** — saves your rating with the optional note. The **Rate** tab shows unrated items one at a time, newest first; a thumb saves and moves on. **Browse** opens any older item.
7. **Chat** — plain streaming chat with the same model.

Where it saves: `renders/app_gallery/`
- `<id>.py` — the program, `<id>.glb` — the model
- `gallery.jsonl` — every generation with prompt, score, breakdown
- `ratings.jsonl` — your 👍/👎: prompt, program, score, rating, note, timestamp, model file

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

## Turning outputs into v7 training data (Strict Zero-Z-Fight)

Follow [HANDOFF.md](../HANDOFF.md) for the exact v7 pipeline:
1. Run `python tools\apply_v7_clean_patch.py` to activate the strict zero-Z-fight Stage-3 gate and install `rescore_fixed.py`, `retry_wishlist.py`, and `build_v7_rows.py`.
2. Run `python tools\rescore_fixed.py --workers 6` to filter strictly connected, zero-Z-fight programs.
3. Run `python tools\retry_wishlist.py --server http://127.0.0.1:8080` for single-turn compiler-diagnostic repairs (100% local on RTX 4070S).
4. Run `python tools\build_v7_rows.py --also renders\wishlist_retry --max-box-error 0.05` to build `stage2_train_wishlist_v7.jsonl` (paired studio + batch prompt templates; SFT-only, no GRPO).
