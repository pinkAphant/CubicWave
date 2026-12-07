# Windows 11 NVIDIA Worker — Handoff (`RTX 4070 Super + 64 GB RAM`)

Welcome, Windows-side agent. Your job is to turn this **Windows 11 + RTX 4070 Super (12 GB VRAM) + 64 GB RAM** box into a zero-token-cost LAN worker for Nat's **MacBook Pro (32 GB M1 Pro)** running `CubicWave` and `Kolmo`.

No hedging, no toy demos, no bloated frameworks. Make the endpoints live, verify them with real curl/generation receipts, and hand Nat the LAN URLs.

---

## Hardware Reality (Respect the 12 GB VRAM / 64 GB RAM Split)

- **GPU:** NVIDIA RTX 4070 Super — **12 GB GDDR6X (~504 GB/s)**, real FP8/BF16 Tensor Cores.
- **System RAM:** **64 GB** — huge headroom for MoE expert offloading and diffusion text-encoder offload.
- **Role:** Fast CUDA image factory + local OpenAI-compatible LLM server + Unsloth QLoRA fine-tuner, exposed **only on the Private LAN** (`11434`, `8188`, `8080`).

---

## Step 1: Run the Bootstrap Script (Admin PowerShell)

From an **Administrator PowerShell** in the cloned `CubicWave` repo:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\windows11-nvidia-box\setup-worker.ps1
```

Optional flags:
- `-SkipComfyUI` — only set up Ollama + firewall + LoRA weight downloads first.
- `-SkipModelPulls` — configure services/firewall without downloading multi-GB LLMs yet.
- `-ComfyDir "C:\AI\ComfyUI"` — override where ComfyUI gets installed.

---

## Step 2: What Each Service Owns (Verify All Three)

### A. Ollama LAN LLM Server (`http://<LAN_IP>:11434/v1`)
Configured by `setup-worker.ps1` with:
- `OLLAMA_HOST=0.0.0.0:11434`
- `OLLAMA_FLASH_ATTENTION=1`
- `OLLAMA_KV_CACHE_TYPE=q8_0` (critical on 12 GB VRAM)
- Private-profile-only firewall rule on TCP `11434`.

**Recommended starter models for 12 GB VRAM + 64 GB RAM:**
1. **`hf.co/mradermacher/Qwen3.5-4B-GLB-3D-Coder-GGUF:Q8_0`** (~4.5 GB) — 100% in VRAM, instant procedural Three.js → `.glb` generator.
2. **`qwen2.5-coder:14b`** (~9 GB) — 100% in VRAM, blazing ~80+ tok/s for `sand3d` / TypeScript / Pydantic AI structured outputs.
3. **`nemotron-3.5-lightning`** (30B total / 3B active MoE) or **`qwen3-coder:30b`** (30B / 3.3B active MoE) — attention + KV cache live on the 4070 Super, routed experts spill cleanly into 64 GB system RAM.
4. *(Optional pure `llama-server` upgrade on port `:8080`)*: If Ollama offloads poorly on 30B-A3B MoEs, install `llama.cpp` CUDA build and run `llama-server` with `-ot ".ffn_.*_exps.=CPU" --host 0.0.0.0 --port 8080 -fa` so **100% of attention & KV cache stay in 12 GB VRAM** while MoE experts run out of 64 GB RAM.

**Verify from Mac:**
```bash
curl -s http://<WIN_LAN_IP>:11434/v1/models
```

---

### B. ComfyUI LAN Image Factory (`http://<LAN_IP>:8188`) — Kolmogorov Krea 2 LoRAs
On the M1 Pro, `1024x1024` 8-step Krea 2 Turbo takes **~325–390 seconds**. On the RTX 4070 Super, the exact same render drops to **~10–25 seconds**.

1. **Paid LoRA weights + MANDATORY Key Flip (`fal` -> `ComfyUI` / `Diffusers`):**
   `fal-ai/krea-2-trainer` saves keys with `base_model.model.blocks.*`, which ComfyUI silently drops (`0 keys loaded`) unless remapped to `diffusion_model.blocks.*` (and `transformer.blocks.*` for Diffusers `Krea2Pipeline`).
   Run from the `CubicWave` repo root:
   ```powershell
   python tools/kolmogorov_generate.py download-weights
   python tools/flip_krea2_lora.py --all
   ```
   This downloads all three 234 MB `.safetensors` files AND generates lossless flipped copies in `Kolmogorov-LoRA/local/loras/`:
   - `kolmogorov_architecture_comfyui.safetensors` & `_diffusers.safetensors` (`world` deck)
   - `kolmogorov_people_comfyui.safetensors` & `_diffusers.safetensors` (`people` deck)
   - `kolmogorov_vehicles_comfyui.safetensors` & `_diffusers.safetensors` (`cars` deck)

   **Or skip ComfyUI GUI completely and run the batch factory directly on CUDA:**
   ```powershell
   python tools/kolmogorov_blitz.py --backend cuda --cpu-offload --max-minutes 0
   ```
   **Overnight 450-job interleaved queue (`tools/night_factory_manifest.json` + RGB555 Bayer dither):**
   - Covers 45 PS2/Dreamcast++ vehicle archetypes, 23 A/T/natural people, 15 crowds, 12 bird's-eye pixel-snap traffic jams, and 23 no-fake-door storefronts/buildings across interleaved `normal` and `extra_dither_grungy` waves.
   - Run locally on Mac (`$0` via Draw Things `.ckpt` sidecars) or via `fal`:
     ```bash
     python3 tools/kolmogorov_night_factory.py --backend local --loop-forever --max-hours 10
     ```

2. **Wire them into ComfyUI:**
   - Copy or symlink those 3 `.safetensors` into `<ComfyDir>\models\loras\`.
   - Set up the **Krea 2 Turbo** (FP8 / GGUF Q6_K/Q8_0) workflow + Qwen 3 VL text encoder + Qwen Image VAE inside ComfyUI (check exact Krea 2 / Flux-compatible ComfyUI nodes current in this ComfyUI checkout; use `--lowvram` or ComfyUI's automatic 64 GB RAM offload so the 12 GB 4070 Super never OOMs).
   - **Exact validated generation parameters** (from `Kolmogorov-LoRA/presets.json`):
     - `steps`: `8`
     - `cfg`: `1.0`
     - `lora_weight`: `0.85`
     - `width` × `height`: `1024×1024` (or `512×512` / `768×768` for rapid iteration)
   - **CRITICAL PROMPT RULE:** Always keep the style trigger tail on custom prompts or Krea 2 snaps back to photorealism:
     > `Low-poly real-time 3D game screenshot with blunt faceted geometry, dense chunky point-sampled pixel textures, hard aliased edges and bright clear light.`
   - Expose ComfyUI on LAN (`--listen 0.0.0.0 --port 8188`) and verify `/system_stats` from both localhost and the Mac LAN IP.
   - Bonus mission for the Windows agent: write a tiny `windows11-nvidia-box/comfy_client.py` (or add a `--comfy-url http://<WIN_IP>:8188` backend flag to `tools/kolmogorov_generate.py`) so Nat's Mac can submit the exact same presets to the 4070 Super with receipts!

---

### C. Optional Next-Stage Unlock: Unsloth QLoRA Fine-Tune (`sand3d` Specialist)
`CubicWave` already has **469 Khronos-VALID** procedural 3D Python programs in `sand3d/programs/` + structured specs in `sand3d/queue.json` (plus 106k more via `sand3d/hf_fetch.py`).

On this 12 GB RTX 4070 Super + 64 GB RAM:
- Use **Unsloth** (`uv venv .venv-unsloth`, PyTorch CUDA + `unsloth`) to QLoRA fine-tune **`Qwen2.5-Coder-7B-Instruct`** or **`Qwen3-8B`** or **`Qwen3.5-4B`** on `(queue spec -> working sand3d Python)` in ~5–10 minutes.
- Export the merged GGUF straight into Ollama as `cubicwave-sand3d:latest` so both Mac and Windows can run a custom, zero-token, zero-refusal CubicWave coder forever.

---

## Done Criteria (Leave a Receipt!)

Before calling this done, verify and report:
1. `nvidia-smi` output (exact GPU name, driver, VRAM).
2. Exact Windows LAN IPv4 address.
3. `curl http://<LAN_IP>:11434/v1/models` returns the pulled models + 1 real test completion timing (tok/s).
4. All 3 `kolmogorov_*.safetensors` present and verified against receipt sizes (`234,677,352` bytes each).
5. ComfyUI responding at `http://<LAN_IP>:8188/system_stats` + 1 timed `1024x1024` proof render with `kolmogorov_architecture.safetensors` showing seconds-per-image vs the Mac's 393 s baseline.
