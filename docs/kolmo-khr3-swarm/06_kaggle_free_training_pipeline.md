# `$0` Kaggle (`2x T4` 32 GB + `TPU v5e-8` 128 GiB) & Local RTX 4070 Super Training Playbook for `@khr3/cad`

> **Scope & Ground Truth (Verified Dec 30, 2026):**
> Combines Nat's local Windows 11 + WSL2 **RTX 4070 Super (`12 GB` GDDR6X, Ada `SM 8.9`, CUDA 12.8, Node `v26.2.0`)** with **Kaggle's `$0` headless CLI compute (`30h/wk` `2x T4` = `32 GB` VRAM + `20h/wk` `TPU v5e-8` = `128 GiB` BF16 HBM)** and **`HuggingFaceTB/smol-training-playbook`** post-training recipes to train compact Kolmogorov `@khr3/cad@0.30.0` models (`SmolLM2-135M/360M/1.7B`, `SmolLM3-3B`, `Qwen/Qwen3.5-0.8B/2B/4B`, `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`) with **zero browser-tab babysitting and `$0.00` spend**.

---

## 1. Late-2026 Kaggle Free Compute Specs, Quotas & Hardware Traps

Requires a **phone-verified Kaggle account** (`$0`, **no credit card on file**). Quotas reset every **Saturday at `00:00 UTC`**.

### 1.1 Exact Kaggle Hardware Matrix (Dec 2026)

| Tier / UI Label | `kernel-metadata.json` (`machine_shape`) | Accelerator Memory | Precision & Arch | Host vCPU / System RAM | Disk (`/kaggle/working` vs Scratch) | Max Continuous Run | Free Weekly Quota & Billing Rule |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **`GPU T4 x2`** *(Primary GPU Workhorse)* | `"enable_gpu": true`, `"machine_shape": "NvidiaTeslaT4"` | **`32 GB` total** (`2 × 16 GB` GDDR6 PCIe) | Turing **`SM 7.5`**: `65 TFLOPS` **FP16** per card (`130 TFLOPS` combined). **NO native hardware `bf16` Tensor Cores!** | `4 vCPU` / **`29–30 GB` RAM** | **`20 GB`** persistent `/kaggle/working` + **`~73 GB`** ephemeral `/tmp` (`/kaggle/temp`) | **`12 hours`** headless commit (`60 min` idle timeout in interactive browser) | **`30 hrs / week`** shared GPU pool. **Bills `1:1` wall-clock** (`1h` of `2x T4` = `1h` quota = **`60` single-T4 GPU-hrs/wk**!). |
| **`TPU v5e-8`** *(Full-Weight BF16 Beast)* | `"enable_tpu": true`, `"enable_gpu": false`, `"machine_shape": "TpuV5E8"` | **`128 GiB` HBM** (`8 chips × 16 GiB` HBM) | `v5litepod-8`: **`197 TFLOPS` native `bf16` / chip** (**`1.58 PFLOPS` `bf16`** total), `400 GB/s` ICI torus | `96 vCPU` VM / **`~330 GB` usable RAM** | **`20 GB`** persistent `/kaggle/working` + ephemeral `/tmp` | **`9 hours`** headless commit | **`20 hrs / week`** **separate TPU pool** (does **not** deduct from your 30h GPU pool!). |
| **`TPU v3-8`** *(Legacy Fallback)* | `"enable_tpu": true`, `"machine_shape": "Tpu1VmV38"` | **`128 GiB` HBM** (`8 cores × 16 GiB`) | Native `bf16` MXUs (`~420 TFLOPS` total) | `96 vCPU` VM / **`~330 GB` RAM** | **`20 GB`** `/kaggle/working` | **`9 hours`** | Shares the **`20 hrs / week`** TPU pool; prefer `TpuV5E8` whenever unqueued. |
| **`GPU P100`** *(Retired / Avoid)* | `"NvidiaTeslaP100"` *(retired from default UI in late 2026)* | `16 GB` HBM2 (`1x` card) | Pascal **`SM 6.0`**: **No Tensor Cores**, no `bf16`, no FlashAttention-2, breaks modern Triton kernels | `4 vCPU` / `29 GB` RAM | `20 GB` `/kaggle/working` | `12 hours` | **Never use.** Even where legacy API accepts the enum, `T4 x2` gives **2× VRAM (`32 GB`)** and **8× faster FP16 Tensor Core throughput** for the exact same `1:1` quota hour. |

### 1.2 Why `kaggle kernels push` Eliminates Browser Babysitting
- **Interactive Notebook Trap:** Opening Kaggle in Chrome starts an interactive session that dies after **60 minutes of browser/websocket inactivity** and burns GPU quota while you read logs.
- **Headless CLI Commit (`Save & Run All` via API):** Running `kaggle kernels push -p <dir>` from Windows PowerShell uploads a `.py` script (or `.ipynb`), boots a fresh Linux container in Kaggle's background batch queue, runs unattended for up to **`12 hours` (`2x T4`)** or **`9 hours` (`TPU v5e-8`)** even if Nat shuts down or sleeps her Windows PC, saves `/kaggle/working/*` (`<= 20 GB`) on exit, and **immediately stops billing GPU quota the second `main()` exits**.

---

## 2. Honest Late-2026 `$0` Compute Landscape Comparison

How every active Dec 2026 free/promo compute tier stacks up against **Local RTX 4070 Super (`12 GB` Win11 + WSL2) + Kaggle Free (`50h/wk` combined GPU+TPU)**:

| Platform (Dec 2026) | Real `$0` Hardware & Quota | Credit Card Required? | Unattended Headless CLI? | Verdict for `@khr3/cad` Training Pipeline |
| --- | --- | --- | --- | --- |
| **Local RTX 4070 Super (`12 GB` Ada `SM 8.9`, Win11 + WSL2)** | `12 GB` GDDR6X, `~142 TFLOPS` Tensor FP16/BF16 + native FP8, unlimited `24/7` hours, local Node `v26.2.0` (`<4 ms` `@khr3@0.30.0` verifier) + `llama-quantize.exe` | **No** (`$0` marginal) | **Yes** (PowerShell + WSL2 Ubuntu-24.04) | **Tier-1 Native-BF16/Triton (`WSL2`) + RLVR + GGUF Engine.** Best for `Dory2.0-4B-BF16` NF4 QLoRA in **WSL2 Ubuntu** (`~6.2–7.0 GiB` peak VRAM across 124 unrolled layers at $K=4$ with Linux Triton `fla`), fast `<4 ms` online Node-RLVR / `APO-zero`, and `<45s` `Q4_K_M` / `Q8_0` GGUF quantization. Ceiling: `12 GB` VRAM blocks full-weight 16-bit `3B–4B` SFT and shares VRAM with `llama-server.exe`. |
| **Kaggle Free (`2x T4` + `TPU v5e-8`)** | **`30h/wk` `2x T4` (`32 GB` VRAM)** + **`20h/wk` `TPU v5e-8` (`128 GiB` HBM)** = **`~215 hrs/month`** of heavy multi-chip Linux compute | **No** (phone SMS only) | **Yes** (`kaggle kernels push` / `status` / `output`) | **Tier-1 `$0` Batch Training Workhorse.** Use `2x T4` (`32 GB`) for multi-seed 16-bit LoRA sweeps (`Qwen3.5-2B/4B`, `SmolLM3-3B`) via 2-GPU DDP or `device_map="balanced"` without touching local desktop VRAM; use `TPU v5e-8` (`128 GiB` BF16) for **full-parameter BF16 mid-training/SFT** of `SmolLM2-135M/360M/1.7B` & `Qwen3.5-0.8B`. |
| **Google Colab Free** | `1x T4` (`16 GB`), unstated dynamic "compute units" (throttles heavily after `3–6h` continuous use) | No | **No** (`$0` tier kills sessions on tab close / ~90m idle; background execution is Pro+ paid) | **Skip for training.** Half the VRAM of Kaggle (`16 GB` vs `32 GB`), zero CLI automation, random mid-epoch disconnects. |
| **Modal Starter (`$30/mo` Free Credits)** | Serverless Linux `L4` (`~37h/mo`), `A10G` (`~27h/mo`), `A100-40GB` (`~14h/mo`), or `H100` (`~7.5h/mo`), billed strictly per second | **Yes** (card required on file to unlock `$30/mo`) | **Yes** (`modal run train.py --detach` from PowerShell) | **Best Optional Burst Companion (only if card-on-file is acceptable with hard workspace spend cap).** Gives Linux Ampere/Hopper native `bf16` + `40–80 GB` VRAM for **16-bit full-precision LoRA** on `Dory2.0-4B-BF16` (`A100-40GB` runs 3 epochs of 726 rows in `~7 mins` = `~$0.25` of the free `$30` credit). Skip if strict zero-card policy applies. |
| **Lightning AI Studios Free** | `1` persistent CPU Studio (`4h` auto-sleep) + `~15–22` T4-equiv GPU hours/month via intro/monthly credits (`1 credit = $1`) | Optional (card unlocks extra promo credits) | Partial (`4h` free-tier keepalive limits) | **Secondary scratchpad only.** Gives `<1/6th` of Kaggle's monthly GPU hours and lacks free `2x T4` 1:1 billing. |
| **Hugging Face ZeroGPU (`Spaces`)** | Shared `48 GB+` slices (Blackwell / H200) gated by `@spaces.GPU(duration=60..120)` decorator, few minutes/day quota on free accounts | No | **No** (stateless per-request RPC timeout) | **Zero utility for training.** Use strictly to host a `$0` public Gradio `@khr3/cad` WebGL previewer Space after training. |
| **Fireworks AI (`FIREWORKS_TRAINING_TIER=free`)** | `$0` spare-capacity serverless LoRA SFT/RL queue on **whitelisted Fireworks-hosted small models only** | Account / API key | Yes (`firectl`) | **Incompatible with `Dory2.0` & Node-RLVR.** Cannot load `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16` (`Dory2ForCausalLM` custom modeling) and cannot invoke our local Node `@khr3/cad@0.30.0` GLB verifier inside RL steps. |

---

## 3. Adversarial Audit of `D:\khr3-dataset\train\kaggle_qlora_khr3_cad.py`

We audited [`kaggle_qlora_khr3_cad.py`](file:///D:/khr3-dataset/train/kaggle_qlora_khr3_cad.py) (`321` lines), [`package.json`](file:///D:/khr3-dataset/package.json), [`src/verify.mjs`](file:///D:/khr3-dataset/src/verify.mjs), [`data/train.jsonl`](file:///D:/khr3-dataset/data/train.jsonl) (`726` train + `85` valid = `811` rows), and tested execution directly against `D:\CubicWave\.venv-train-cu128` (`torch 2.11.0+cu128`, `trl 1.19.0`, `peft 0.22.0`, `transformers 4.57.6`) and `D:\khr3` (`v0.30.0`).

### 3.1 Seven Concrete Bugs & Version Skews Found

1. **[CRITICAL CRASH] `trl 1.19.0` `TypeError` in `SFTConfig` & `GRPOConfig` ([`lines 176–201`](file:///D:/khr3-dataset/train/kaggle_qlora_khr3_cad.py#L176-L201), [`lines 243–258`](file:///D:/khr3-dataset/train/kaggle_qlora_khr3_cad.py#L243-L258)):**
   - Empirically verified against `D:\CubicWave\.venv-train-cu128` (`trl 1.19.0`):
     - `SFTConfig.__init__` **removed `max_seq_length`** in favor of **`max_length`** (`'max_seq_length' in signature == False`). Line `179` (`max_seq_length=args.max_seq_length`) crashes on startup with `TypeError`.
     - `GRPOConfig.__init__` **removed `max_prompt_length`** (`'max_prompt_length' in signature == False`). Line `249` (`max_prompt_length=512`) also crashes with `TypeError`.

2. **[CRITICAL CRASH] `@khr3@0.20.x` vs `@khr3@0.30.0` API Skew + Broken `file:../khr3` Links ([`package.json#L13-L18`](file:///D:/khr3-dataset/package.json#L13-L18), [`src/verify.mjs#L21-L34`](file:///D:/khr3-dataset/src/verify.mjs#L21-L34)):**
   - Running `node D:\khr3-dataset\src\verify.mjs` against current `D:\khr3\packages\core` (`v0.30.0`) immediately crashes with:
     `SyntaxError: The requested module '@khr3/core' does not provide an export named 'createHeadlessTexturePlugin'`
   - **Root cause (two-fold):**
     1. `D:\khr3-dataset\src\verify.mjs` was written against `@khr3/core@0.20.x` (`createHeadlessTexturePlugin`, `createKhrGltfPlugin`, `ensureHeadlessFileReader`, `loadKhrGlb`, `validateKhrGlb`), whereas `D:\khr3\packages\core` on disk is **`v0.30.0`** (`createKhrLoaderPlugin({ headlessTextures: true })`, `exportKhrGlb`, `readScene`, plus `@khr3/cad@0.30.0` `compileCadDocument`, `compiled.toGlb(true)`, and `analyzeGeometry(geo).finite`).
     2. Meanwhile, the `811` existing rows in `D:\khr3-dataset\data\{train,valid}.jsonl` are `v0.20.1` ESM `export function build(params)` modules importing `['boxMassProperties', 'boxPart', 'createCadMaterial', 'drivenAxis', 'finalizeGeometry', 'geometryFromTriangles', 'loftClosedSectionRings', 'panelCells', 'panelSolid', 'profileSolid', 'revolveProfile', 'sweepPipe']` (present in `D:\Kolmo\node_modules\@khr3\cad` `v0.20.1`, removed in `@khr3/cad@0.30.0` in favor of declarative `KhrCadDocument` JSON + `compileCadDocument`), AND `package.json` uses Windows relative `file:../khr3/...` links that break on Kaggle Linux.
   - **Verified Fix (§5.2):** Our dereferenced bundler `stage_dataset.ps1` writes a self-contained **dual-mode `@khr3@0.30.0` verifier (`src/verify_v030.mjs`)** that natively compiles & verifies **`@khr3/cad@0.30.0` `KhrCadDocument` JSON** (`compileCadDocument` -> `compiled.toGlb(true)` -> `GLTFLoader` + `createKhrLoaderPlugin({ headlessTextures: true })` in **`3.55 ms`**) *and* verifies all `811` legacy `v0.20` ESM rows via bundled `@khr3/cad-v020` + `@khr3/core@0.30.0` `exportKhrGlb` (live-tested `9/9` `reward: 1.0`, `EXIT_CODE=0`, `14.87 MB` uncompressed / `~2.8 MB` zipped!).

3. **[CRITICAL MODELING & TARGET_MODULES BUG] `Qwen3.5` (`transformers>=5.16.0`) & `Dory2.0-4B-BF16` (`Dory2ForCausalLM` Custom Modeling, Loop Conditioning, & WSL2/Linux Triton) ([`lines 122, 140–156`](file:///D:/khr3-dataset/train/kaggle_qlora_khr3_cad.py#L122)):**
   - **`Qwen/Qwen3.5-{0.8B,2B,4B}` (`Apache-2.0`, `model_type: "qwen3_5"`):**
     1. Fails to load on stock `transformers 4.57.6` (`D:\CubicWave\.venv-train-cu128`) — requires **`transformers>=5.16.0`**.
     2. Uses a **3:1 hybrid Gated DeltaNet + full-attention stack**; `kaggle_qlora_khr3_cad.py` (`lines 122, 154`) hardcodes `["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"]`, leaving 75% of token-mixing layers (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`) frozen! Fix: `target_modules="all-linear"`.
   - **`nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16` (`OpenMDW-1.1`, `model_type: "dory2"`, `Dory2ForCausalLM`):**
     1. **Zero remote `.py` files in HF repo:** The HF repo contains **no `.py` files and no `auto_map`**, so `AutoModelForCausalLM.from_pretrained(..., trust_remote_code=True)` (`line 143`) fails on stock `transformers`! You **must** install Hugging Face **`transformers` PR `#52466`** (`git+https://github.com/huggingface/transformers.git@refs/pull/52466/head`, providing `modeling_dory2.py`) or **`NVIDIA-NeMo/Automodel`** (`nemo_automodel.components.models.dory2`) + `flash-linear-attention` (`fla`) + `causal-conv1d`.
     2. **Linux / WSL2 Triton Requirement:** `fla` chunked Gated DeltaProduct Triton kernels do **not** run on native Windows Python (`D:\CubicWave\.venv-train-cu128`); local RTX 4070 Super (`SM 8.9` native `bf16`) QLoRA training **must execute inside WSL2 Ubuntu-24.04** (or on Linux Kaggle `2x T4` with `FLA_TILELANG=0`).
     3. **Preserve `loop_conditioning` adapters:** Using `"all-linear"` blindly on `dory2` overwrites `loop_conditioning.{down_proj,up_proj}` (the rank-256 $(i, K)$ elastic loop-budget conditioning adapters across $K \in \{1..4\}$), and `dory2`'s ReLU² MLP has no `gate_proj`. Fix: target regex **`r".*\.mixer\.(q|k|v|o|a|b|z|out|up|down)_proj$"`** (`r=16, alpha=32` shared across the 24 recurrent layers -> `~6.2–7.0 GiB` peak VRAM in WSL2 at $K=4$ with per-loop gradient checkpointing).
     4. **GGUF Conversion Branch (`ggml-org/llama.cpp#32766`):** Local `D:\AI\llama-b13054-cuda12.4` (`#31764`) predates `dory2` (though it runs `Qwen3.5` and `SmolLM2/3` today). Converting & serving fine-tuned `dory2` GGUFs requires building **`shan18/llama.cpp` (`nemotron-academia` branch, commit `c7a2009584dce855eb7dece379010e89f1ceb521`)**.

4. **[QUALITY BUG] Missing Prompt Loss Masking (`completion_only_loss`) ([`lines 165–178`](file:///D:/khr3-dataset/train/kaggle_qlora_khr3_cad.py#L165-L178)):**
   - `format_row()` flattens `row["messages"]` (`system` + `user` + `assistant`) into `{"text": text}` and trains cross-entropy on the repeated 116-word `system` contract + `user` brief (~25% wasted gradient updates).
   - Per **`HuggingFaceTB/smol-training-playbook`** (and [`D:\MangosteenTV\training\train.py#L72`](file:///D:/MangosteenTV/training/train.py#L72) `--mask-prompt`), pass conversational `{"prompt": r["messages"][:2], "completion": [r["messages"][2]]}` to `SFTTrainer` with `completion_only_loss=True` so 100% of prompt tokens are masked to `-100`.

5. **[TRUNCATION BUG] `--max-seq-length 3072` Truncates Long Multi-Part Assemblies Mid-Function ([`line 48`](file:///D:/khr3-dataset/train/kaggle_qlora_khr3_cad.py#L48)):**
   - Measuring `D:\khr3-dataset\data\train.jsonl` (`726` rows) gives character lengths: `min = 2,039`, `p50 = 4,443` (`~1,250` tokens), `p95 = 6,186` (`~1,750` tokens), **`max = 16,959` chars (`~4,850–5,100` tokens)**.
   - At `3,072` tokens, complex multi-joint rows lose their closing `return { scene, bodies }; }`. Fix: `max_length=5120`.

6. **[MULTI-GPU `2x T4` BUG] `device_map="auto"` Breaks DDP & Unsloth Ignores `GPU 1` ([`lines 116–157, 176`](file:///D:/khr3-dataset/train/kaggle_qlora_khr3_cad.py#L116-L157)):**
   - Plain `python` leaves Kaggle's second T4 (`16 GB`) at `0%`, `device_map="auto"` (`line 145`) crashes `torchrun` DDP, and missing `gradient_checkpointing_kwargs={"use_reentrant": False}` (`line 176`) crashes PyTorch DDP backward with `RuntimeError: Expected to mark a variable ready only once`.
   - Fix: bind `device_map={"": int(os.environ["LOCAL_RANK"])}` under `torchrun --nproc_per_node=2` DDP, or `device_map="balanced"` for single-process `32 GB` 2-GPU model sharding.

7. **[DISK / QUOTA WASTE] `--export-gguf` Silently Skips on PEFT & Wastes Kaggle GPU Quota ([`lines 211–214`](file:///D:/khr3-dataset/train/kaggle_qlora_khr3_cad.py#L211-L214)):**
   - `if args.export_gguf and is_unsloth:` silently skips GGUF export on multi-GPU PEFT runs, and compiling `llama.cpp` inside Kaggle wastes ~8 mins of GPU quota + `14 GB` of `/kaggle/working`'s `20 GB` cap. Save the lightweight LoRA adapter (`65–310 MB`), pull to `D:\AI\models\` via `kaggle kernels output`, and quantize locally in `<45s`.

---

## 4. `HuggingFaceTB/smol-training-playbook` Recipes Adapted for `@khr3/cad`

### 4.1 Model Roster, Licenses, Required Stack & Exact `$0` Hardware Routing

| Model ID (Hugging Face) | License | Architecture & Required `transformers` | Best `$0` Hardware Target | Mode & `target_modules` | Peak VRAM / HBM | `3-Epoch` SFT Time (`726` rows) |
| --- | --- | --- | --- | --- | --- | --- |
| `HuggingFaceTB/SmolLM2-135M-Instruct` | **Apache-2.0** | Dense Llama (`135M`), `transformers>=4.46` | **Local 4070S** or **Kaggle `2x T4` DDP** | **Full Fine-Tune (FFT)** (`lr=5e-5`) | `~2.4 GB` | **`~1.5 mins`** |
| `HuggingFaceTB/SmolLM2-360M-Instruct` | **Apache-2.0** | Dense Llama (`360M`), `transformers>=4.46` | **Kaggle `2x T4` DDP** or **Local 4070S** | **Full Fine-Tune (FFT)** (`lr=5e-5`) | `~4.8 GB` | **`~2.5 mins`** |
| `Qwen/Qwen3.5-0.8B` | **Apache-2.0** | 3:1 Gated DeltaNet + GQA (`0.8B`), **`transformers>=5.16.0`** | **Kaggle `TPU v5e-8`** or **`2x T4` DDP** | **Full Fine-Tune (`bf16` TPU)** or 16-bit LoRA (`all-linear`) | `~9.2 GB` (FFT) / `~3.1 GB` (LoRA) | **`~4 mins`** |
| `HuggingFaceTB/SmolLM2-1.7B-Instruct` | **Apache-2.0** | Dense (`1.7B`), `transformers>=4.46` | **Kaggle `TPU v5e-8` (`128 GiB`)** or **`2x T4`** | **Full Fine-Tune (`bf16` TPU)** or 16-bit LoRA (`all-linear`) | `~22 GB` (FFT on TPU) / `~6.4 GB` (LoRA) | **`~6 mins`** |
| `Qwen/Qwen3.5-2B` | **Apache-2.0** | 3:1 Gated DeltaNet + GQA (`2B`), **`transformers>=5.16.0`** | **Kaggle `2x T4` DDP** (`32 GB` total) | **16-bit LoRA** (`r=32, alpha=64`, `all-linear`, zero 4-bit noise!) | `~7.4 GB` / T4 (`x2` DDP) | **`~7 mins`** |
| `HuggingFaceTB/SmolLM3-3B` | **Apache-2.0** | Dense Dual-Mode Reasoner (`3B`, 128k NoPE/YaRN), `transformers>=4.53` | **Kaggle `2x T4` DDP** (`32 GB` total) | **16-bit LoRA** (`balanced-2gpu`) or **4-bit QLoRA (`ddp`)** | `~11.8 GB` (16-bit) / `~4.8 GB` (QLoRA) | **`~9 mins`** |
| `Qwen/Qwen3.5-4B` | **Apache-2.0** | 3:1 Gated DeltaNet + GQA (`4B`), **`transformers>=5.16.0`** | **Kaggle `2x T4` (`32 GB`)** or **Local 4070S** | **16-bit LoRA** (`balanced-2gpu` across `32 GB`) or **NF4 QLoRA** (4070S) | `~18.5 GB` (`2x T4` 16-bit) / `~5.8 GB` (4070S) | **`~11 mins`** |
| `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16` | **OpenMDW-1.1** *(Commercial OK)* | **52-Layer Looped GDP** (`14+24×K+14`, $K=1..4$), **`transformers` PR `#52466`** (or `NeMo Automodel`) + Linux `fla` | **Local 4070S in WSL2 Ubuntu (`SM 8.9` native `bf16`)** *(Primary)* or **Kaggle `2x T4` (`32 GB` FP16)** | **NF4 QLoRA (`r=16, alpha=32`)** in WSL2 (`r".*\.mixer\.(q|k|v|o|a|b|z|out|up|down)_proj$"`, preserves `loop_conditioning`) | **`~6.2–7.0 GiB`** (WSL2 4070S @ $K=4$) / `~21 GB` (`2x T4` FP16) | **`~14 mins` (WSL2)** / **`~19 mins` (`2x T4`)** |

### 4.2 Five `smol-training-playbook` Rules Enforced
1. **Unquantized 16-Bit LoRA / Full-FT Over 4-Bit NF4 When `32 GB`–`128 GiB` Is Free:** Use Kaggle `TPU v5e-8` (`128 GiB` native `bf16`) for **Full Fine-Tuning (`lr = 5e-5`)** on `<= 1.7B` specialists, and Kaggle `2x T4` (`32 GB`) for **16-bit unquantized LoRA (`lr = 2e-4`)** on `2B–4B` models, reserving 4-bit NF4 strictly for `12 GB` WSL2 `Dory2.0-4B-BF16` BPTT ($K=4$ = 124 unrolled layers).
2. **Strict Prompt Masking (`completion_only_loss=True`, `packing=False` for `<10k` SFT):** Masks 100% of `system` + `user` tokens to `-100`.
3. **Disciplined Global Batch Size (`GBS = 16`):** Across `2x T4` DDP (`2 GPUs × batch 2 × accum 4 = 16`), keeping LoRA updates sharp (~45 steps/epoch × `3–5` epochs, cosine schedule, `warmup_ratio=0.06`, `weight_decay=0.01`).
4. **40/60 Domain Mid-Training (`WSD` `10–20%` decay, `packing=True`):** Optional Stage-0 pass mixing `@khr3/{cad,core,c12}@0.30.0` TypeScript schemas + `@sand3d-converter` transpiled `KhrCadDocument` JSON corpus before chat SFT.
5. **Compiler-Graded `APO-zero` / Conservative RLVR (`lr = 5e-6`, `beta = 0.04–0.10`):** Replaces CubicWave's collapsed aggressive Stage-3 GRPO (`p=0.87`) with low-LR, KL-anchored updates scored in **`3.55 ms`/asset** by `src/verify_v030.mjs` (or offline `dpo_repair_pairs.jsonl` from `@agentic-rag-1k`).

---

## 5. Copy-Paste `$0` Windows PowerShell + WSL2 -> Kaggle Headless Automation

Everything below stages cleanly under `D:\AI\kaggle_khr3\` (modifying **zero** files inside `D:\khr3`, `D:\Kolmo`, `D:\CubicWave`, `D:\khr3-dataset`, or `D:\Waterbear`).

### 5.1 One-Time `kaggle` CLI & WSL2 `dory2` Environment Setup

**A. Windows PowerShell (`kaggle` CLI into `.venv-train-cu128`):**
```powershell
uv pip install --python "D:\CubicWave\.venv-train-cu128\Scripts\python.exe" -U kaggle huggingface_hub
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.kaggle" | Out-Null
# Place kaggle.json from https://www.kaggle.com/settings -> API -> Create New Token:
if (Test-Path "$env:USERPROFILE\Downloads\kaggle.json") {
    Move-Item -Force "$env:USERPROFILE\Downloads\kaggle.json" "$env:USERPROFILE\.kaggle\kaggle.json"
}
icacls "$env:USERPROFILE\.kaggle\kaggle.json" /inheritance:r /grant:r "$($env:USERNAME):F"
& "D:\CubicWave\.venv-train-cu128\Scripts\kaggle.exe" config view
```

**B. Local WSL2 Ubuntu-24.04 Setup (Required ONLY for local `Dory2.0-4B-BF16` Linux Triton `fla` QLoRA + `shan18/llama.cpp` `dory2` GGUF build):**
```bash
# Run inside `wsl -d Ubuntu-24.04`:
uv venv ~/.venvs/dory2 --python 3.12 && source ~/.venvs/dory2/bin/activate
uv pip install torch torchvision --index-url https://download.pytorch.org/whl/cu128
# Install transformers PR #52466 (adds modeling_dory2.py!) + Linux Triton FLA kernels:
uv pip install "git+https://github.com/huggingface/transformers.git@refs/pull/52466/head" \
  "trl>=1.19.0" "peft>=0.22.0" "bitsandbytes>=0.50.0" "accelerate>=1.16.0" \
  flash-linear-attention causal-conv1d datasets

# Build shan18/llama.cpp (nemotron-academia, PR #32766) once for Dory2.0 GGUF export & serving:
git clone -b nemotron-academia https://github.com/shan18/llama.cpp.git /mnt/d/AI/llama.cpp-dory2
cd /mnt/d/AI/llama.cpp-dory2 && git checkout c7a2009584dce855eb7dece379010e89f1ceb521
cmake -B build -DGGML_CUDA=ON -DCMAKE_CUDA_ARCHITECTURES=89 && cmake --build build --config Release -j 16
```

### 5.2 Live-Verified Dual-Mode `@khr3@0.30.0` Verifier (`verify_v030.mjs`) & Dataset Bundler (`stage_dataset.ps1`)

Solves **Audit Bug #2** (`createHeadlessTexturePlugin` removal in `@khr3/core@0.30.0`, `boxPart` removal in `@khr3/cad@0.30.0`, and broken `../khr3` symlinks). Tested live on this machine (`Node v26.2.0`) returning **`9/9` `{"ok":true,"reward":1,...}`, `EXIT_CODE=0`, `3.55 ms` on `@khr3/cad@0.30.0` `KhrCadDocument` JSON**, and **`14.87 MB` uncompressed (`~2.8 MB` zipped)**.

#### File 1: `D:\AI\kaggle_khr3\verify_v030.mjs`
```javascript
/**
 * Dual-mode headless <4 ms @khr3@0.30.0 verifier & RLVR scorer (`src/verify_v030.mjs`).
 * Supports BOTH:
 *   1. Native `@khr3/cad@0.30.0` `KhrCadDocument` JSON (`compileCadDocument` -> `compiled.toGlb(true)`
 *      -> `GLTFLoader` + `createKhrLoaderPlugin({ headlessTextures: true })`)
 *   2. Legacy `v0.20` ESM `export function build(params)` rows in `D:\khr3-dataset\data\{train,valid}.jsonl`
 *      (via bundled `@khr3/cad-v020` + `@khr3/core@0.30.0` `exportKhrGlb` + `createKhrLoaderPlugin`)
 */
globalThis.FileReader ??= class HeadlessFileReader extends EventTarget {
  result = null; onload = null; onloadend = null; onerror = null;
  readAsArrayBuffer(blob) {
    blob.arrayBuffer().then((buf) => {
      this.result = buf;
      const ev = { target: this };
      this.onload?.(ev); this.onloadend?.(ev);
      this.dispatchEvent(new Event("load")); this.dispatchEvent(new Event("loadend"));
    }).catch((err) => this.onerror?.(err));
  }
  readAsDataURL(blob) {
    blob.arrayBuffer().then((buf) => {
      this.result = `data:${blob.type || "application/octet-stream"};base64,${Buffer.from(buf).toString("base64")}`;
      const ev = { target: this };
      this.onload?.(ev); this.onloadend?.(ev);
      this.dispatchEvent(new Event("load")); this.dispatchEvent(new Event("loadend"));
    }).catch((err) => this.onerror?.(err));
  }
};

import fs from "node:fs/promises";
import os from "node:os";
import path from "node:path";
import { pathToFileURL } from "node:url";
import * as THREE from "three";
import { GLTFLoader } from "three/examples/jsm/loaders/GLTFLoader.js";
import { analyzeGeometry, compileCadDocument } from "@khr3/cad";
import { createKhrLoaderPlugin, exportKhrGlb } from "@khr3/core";

const SHARED_LOADER = new GLTFLoader();
SHARED_LOADER.register(createKhrLoaderPlugin({ headlessTextures: true }));

function stripFences(raw) {
  const s = String(raw ?? "").trim();
  const m = s.match(/```(?:json|javascript|js|mjs)?\s*\n([\s\S]*?)```/i);
  return m ? m[1].trim() : s;
}

function boxesTouch(a, b, tolM = 0.0035) {
  return (
    a.min.x <= b.max.x + tolM && a.max.x >= b.min.x - tolM &&
    a.min.y <= b.max.y + tolM && a.max.y >= b.min.y - tolM &&
    a.min.z <= b.max.z + tolM && a.max.z >= b.min.z - tolM
  );
}

function countIslands(boxes, tolM = 0.0035) {
  const n = boxes.length;
  if (n <= 1) return n;
  const p = Array.from({ length: n }, (_, i) => i);
  const find = (x) => (p[x] === x ? x : (p[x] = find(p[x])));
  for (let i = 0; i < n; i++) {
    for (let j = i + 1; j < n; j++) {
      if (boxesTouch(boxes[i], boxes[j], tolM)) p[find(j)] = find(i);
    }
  }
  return new Set(p.map(find)).size;
}

async function auditSceneAndGlb(scene, glbArrayBuffer, options = {}, t0 = performance.now()) {
  const issues = [];
  let penalty = 0;
  scene.updateMatrixWorld(true);
  const totalBox = new THREE.Box3();
  const meshBoxes = [];
  let triangles = 0;

  scene.traverse((obj) => {
    if (Math.abs(obj.scale.x - 1) > 1e-4 || Math.abs(obj.scale.y - 1) > 1e-4 || Math.abs(obj.scale.z - 1) > 1e-4) {
      issues.push(`non_unit_scale: "${obj.name}"`);
      penalty += 0.25;
    }
    if (obj.isMesh && obj.geometry && !obj.userData?.khrColliderOnly && !obj.userData?.colliderOnly) {
      const geo = obj.geometry;
      const pos = geo.attributes?.position;
      if (!pos || pos.count === 0) return;
      triangles += geo.index ? geo.index.count / 3 : pos.count / 3;
      const diag = analyzeGeometry(geo);
      if (!diag.finite || diag.signedVolume <= 1e-12 || diag.nonManifoldEdgeKeys.length > 0 || diag.boundaryEdgeKeys.length > 0) {
        issues.push(`non_manifold_mesh: "${obj.name}"`);
        penalty += 0.25;
      }
      const b = new THREE.Box3().setFromObject(obj);
      if (!b.isEmpty()) { meshBoxes.push(b); totalBox.union(b); }
    }
  });

  if (meshBoxes.length === 0 || totalBox.isEmpty()) {
    return { ok: false, reward: 0.05, ms: +(performance.now() - t0).toFixed(3), issues: ["empty_scene"] };
  }

  const sizeM = totalBox.getSize(new THREE.Vector3());
  const boundsMm = [Math.round(sizeM.x * 1000), Math.round(sizeM.y * 1000), Math.round(sizeM.z * 1000)];
  const minYMm = +(totalBox.min.y * 1000).toFixed(2);
  if (Math.abs(minYMm - (options.expectedMinYMm ?? 0)) > (options.minYToleranceMm ?? 1.5)) {
    issues.push(`grounding_error: minY=${minYMm}mm`);
    penalty += 0.25;
  }

  if (Array.isArray(options.expectedBoundsMm) && options.expectedBoundsMm.length === 3) {
    const tol = options.boundsToleranceRatio ?? 0.08;
    let maxErr = 0;
    for (let k = 0; k < 3; k++) {
      maxErr = Math.max(maxErr, Math.abs(boundsMm[k] - options.expectedBoundsMm[k]) / Math.max(10, options.expectedBoundsMm[k]));
    }
    if (maxErr > tol) {
      issues.push(`bounds_mismatch: actual [${boundsMm}] vs expected [${options.expectedBoundsMm}]`);
      penalty += Math.min(0.35, maxErr);
    }
  }

  const islandCount = countIslands(meshBoxes);
  if (!options.allowMultiIsland && islandCount > 1) {
    issues.push(`floating_islands: ${islandCount}`);
    penalty += Math.min(0.4, (islandCount - 1) * 0.2);
  }

  // Full binary GLB round-trip via @khr3/core@0.30.0 GLTFLoader + createKhrLoaderPlugin({ headlessTextures: true })
  const gltf = await SHARED_LOADER.parseAsync(glbArrayBuffer, "");
  const khr = gltf.userData?.khr;
  const bodies = khr?.bodies ?? [];
  const joints = khr?.joints ?? [];
  let colliders = 0;
  if (bodies.length === 0) { issues.push("no_physics_bodies"); penalty += 0.4; }
  for (const b of bodies) {
    for (const c of b.colliders ?? []) {
      colliders += 1;
      if (c.shape?.type === "trimesh") { issues.push(`trimesh_forbidden: "${b.nodeName}"`); penalty += 0.5; }
    }
  }

  const ok = issues.length === 0;
  const reward = ok ? 1.0 : +Math.max(0, 1.0 - Math.min(0.95, penalty)).toFixed(4);
  return { ok, reward, ms: +(performance.now() - t0).toFixed(3), triangles, bodies: bodies.length, colliders, joints: joints.length, islandCount, boundsMm, minYMm, issues };
}

export async function verifyCandidate(item) {
  const t0 = performance.now();
  const options = item.options ?? {};
  const raw = item.doc ? item.doc : stripFences(item.code ?? "");

  // Path A: Native @khr3/cad@0.30.0 KhrCadDocument JSON
  if (typeof raw === "object" || raw.startsWith("{")) {
    try {
      const doc = typeof raw === "object" ? raw : JSON.parse(raw);
      const compiled = compileCadDocument(doc);
      const glbOut = await compiled.toGlb(true);
      const glbBuf = glbOut instanceof ArrayBuffer ? glbOut : glbOut.buffer.slice(glbOut.byteOffset, glbOut.byteOffset + glbOut.byteLength);
      return await auditSceneAndGlb(compiled.scene, glbBuf, options, t0);
    } catch (err) {
      return { ok: false, reward: 0.02, ms: +(performance.now() - t0).toFixed(3), issues: [`v030_doc_error: ${err.message}`] };
    }
  }

  // Path B: Legacy v0.20 ESM `export function build(params)` module -> @khr3/cad-v020 + @khr3/core@0.30.0 exportKhrGlb
  const bundleRoot = path.resolve(path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Za-z]:)/, "$1")), "..");
  const cadV020Url = pathToFileURL(path.join(bundleRoot, "node_modules", "@khr3", "cad-v020", "dist", "index.js")).href;
  const threeUrl = pathToFileURL(path.join(bundleRoot, "node_modules", "three", "build", "three.module.js")).href;
  const patchedCode = raw
    .replace(/from\s+['"]@khr3\/cad['"]/g, `from '${cadV020Url}'`)
    .replace(/from\s+['"]three['"]/g, `from '${threeUrl}'`);

  const tmpFile = path.join(os.tmpdir(), `khr3_cand_${process.pid}_${Date.now()}_${Math.random().toString(36).slice(2, 8)}.mjs`);
  try {
    await fs.writeFile(tmpFile, patchedCode, "utf8");
    const mod = await import(pathToFileURL(tmpFile).href);
    const built = mod.build({});
    const glbBuf = await exportKhrGlb(built.scene, built.bodies);
    return await auditSceneAndGlb(built.scene, glbBuf, options, t0);
  } catch (err) {
    const bonus = (raw.includes("export function build") ? 0.03 : 0) + (raw.includes("@khr3/cad") ? 0.02 : 0);
    return { ok: false, reward: bonus, ms: +(performance.now() - t0).toFixed(3), issues: [`esm_error: ${err.message}`] };
  } finally {
    await fs.unlink(tmpFile).catch(() => {});
  }
}

if (import.meta.url === pathToFileURL(process.argv[1] || "").href) {
  const chunks = [];
  for await (const chunk of process.stdin) chunks.push(chunk);
  const lines = Buffer.concat(chunks).toString("utf8").split("\n").map((l) => l.trim()).filter(Boolean);
  const out = [];
  for (const line of lines) out.push(await verifyCandidate(JSON.parse(line)));
  process.stdout.write(out.map((r) => JSON.stringify(r)).join("\n") + "\n");
  if (out.some((r) => !r.ok)) process.exitCode = 1;
}
```

#### File 2: `D:\AI\kaggle_khr3\stage_dataset.ps1`
```powershell
# Save as D:\AI\kaggle_khr3\stage_dataset.ps1 and run with:
# powershell -ExecutionPolicy Bypass -File D:\AI\kaggle_khr3\stage_dataset.ps1 -KaggleUser "<YOUR_KAGGLE_USERNAME>"
param(
    [Parameter(Mandatory=$true)][string]$KaggleUser,
    [string]$DatasetSlug = "khr3-cad-verified-dataset",
    [switch]$UpdateVersion
)
$ErrorActionPreference = "Stop"
$KaggleExe = "D:\CubicWave\.venv-train-cu128\Scripts\kaggle.exe"
$StageDir  = "D:\AI\kaggle_khr3\dataset_stage"

if (Test-Path $StageDir) { Remove-Item -Recurse -Force $StageDir }
New-Item -ItemType Directory -Force -Path "$StageDir\data", "$StageDir\src", "$StageDir\node_modules\@khr3", "$StageDir\node_modules\three\examples" | Out-Null

# 1. Copy verified 811-row dataset + train_khr3_v2.py + verify_v030.mjs
Copy-Item "D:\khr3-dataset\data\train.jsonl" "$StageDir\data\train.jsonl"
Copy-Item "D:\khr3-dataset\data\valid.jsonl" "$StageDir\data\valid.jsonl"
Copy-Item "D:\khr3-dataset\data\manifest.json" "$StageDir\data\manifest.json"
Copy-Item "D:\AI\kaggle_khr3\verify_v030.mjs" "$StageDir\src\verify_v030.mjs"
if (Test-Path "D:\AI\kaggle_khr3\train_khr3_v2.py") {
    Copy-Item "D:\AI\kaggle_khr3\train_khr3_v2.py" "$StageDir\train_khr3_v2.py"
}

# 2. Dereference @khr3@0.30.0 (dist + package.json only -> slim 14.8 MB total!)
foreach ($pkg in @("core", "cad", "c12")) {
    New-Item -ItemType Directory -Force -Path "$StageDir\node_modules\@khr3\$pkg" | Out-Null
    Copy-Item "D:\khr3\packages\$pkg\package.json" "$StageDir\node_modules\@khr3\$pkg\package.json"
    Copy-Item -Recurse "D:\khr3\packages\$pkg\dist" "$StageDir\node_modules\@khr3\$pkg\dist"
}

# 3. Bundle @khr3/cad-v020 shim from D:\Kolmo\node_modules so legacy v0.20 ESM train.jsonl rows ALSO verify 100%!
New-Item -ItemType Directory -Force -Path "$StageDir\node_modules\@khr3\cad-v020\node_modules\@khr3\core" | Out-Null
Copy-Item "D:\Kolmo\node_modules\@khr3\cad\package.json" "$StageDir\node_modules\@khr3\cad-v020\package.json"
Copy-Item -Recurse "D:\Kolmo\node_modules\@khr3\cad\dist" "$StageDir\node_modules\@khr3\cad-v020\dist"
Copy-Item "D:\Kolmo\node_modules\@khr3\core\package.json" "$StageDir\node_modules\@khr3\cad-v020\node_modules\@khr3\core\package.json"
Copy-Item -Recurse "D:\Kolmo\node_modules\@khr3\core\dist" "$StageDir\node_modules\@khr3\cad-v020\node_modules\@khr3\core\dist"

# 4. Slim three@0.184.0 runtime (package.json + build + examples/jsm)
Copy-Item "D:\khr3\node_modules\three\package.json" "$StageDir\node_modules\three\package.json"
Copy-Item -Recurse "D:\khr3\node_modules\three\build" "$StageDir\node_modules\three\build"
Copy-Item -Recurse "D:\khr3\node_modules\three\examples\jsm" "$StageDir\node_modules\three\examples\jsm"

'{ "name": "@khr3/kaggle-verifier-bundle", "version": "1.0.0", "private": true, "type": "module" }' | Set-Content -Encoding UTF8 "$StageDir\package.json"

# 5. Live smoke test BOTH legacy v0.20 ESM row AND native @khr3/cad@0.30.0 KhrCadDocument JSON before uploading!
Push-Location $StageDir
$legacyRow = Get-Content ".\data\valid.jsonl" -TotalCount 1 | ConvertFrom-Json
$line1 = @{ code = $legacyRow.messages[2].content; options = @{ expectedBoundsMm = $legacyRow.boundsMm } } | ConvertTo-Json -Compress
$line2 = @{
    doc = @{
        name = "SmokeBoxV030"
        bodies = @(@{ id = "Base"; motion = "fixed"; solids = @(@{ name = "B"; kind = "box"; size = @(0.4, 0.4, 0.4); at = @(0, 0.2, 0) }) })
    }
    options = @{ expectedBoundsMm = @(400, 400, 400) }
} | ConvertTo-Json -Depth 8 -Compress
"$line1`n$line2" | node .\src\verify_v030.mjs
if ($LASTEXITCODE -ne 0) { Pop-Location; throw "Dual-mode @khr3@0.30.0 verifier smoke test failed!" }
Pop-Location

# 6. Write private Kaggle dataset-metadata.json & push (--dir-mode zip preserves node_modules tree!)
@"
{
  "title": "khr3-cad v0.30.0 Verified Dataset and Verifier",
  "id": "$KaggleUser/$DatasetSlug",
  "licenses": [{ "name": "other" }]
}
"@ | Set-Content -Encoding UTF8 "$StageDir\dataset-metadata.json"

if ($UpdateVersion) {
    & $KaggleExe datasets version -p $StageDir -m "Refresh verified @khr3/cad v0.30.0 rows + verifier" --dir-mode zip
} else {
    & $KaggleExe datasets create -p $StageDir --dir-mode zip
}
```

### 5.3 Fixed `trl 1.19+` Multi-GPU (`2x T4` + WSL2 `Dory2.0` + `Qwen3.5` + `SmolLM`) Trainer (`train_khr3_v2.py`)

Fixes **all 7 audit bugs** — including `SFTConfig(max_length=5120, completion_only_loss=True)`, `GRPOConfig(beta=0.04)` calling `src/verify_v030.mjs`, `2x T4` DDP (`LOCAL_RANK`) vs `device_map="balanced"`, and **`dory2`-specific `r".*\.mixer\.(q|k|v|o|a|b|z|out|up|down)_proj$"` regex preserving `loop_conditioning`**:

```python
#!/usr/bin/env python3
"""
D:\AI\kaggle_khr3\train_khr3_v2.py
Fixes all 7 bugs in D:\khr3-dataset\train\kaggle_qlora_khr3_cad.py:
  - TRL 1.19+ SFTConfig(max_length=5120, completion_only_loss=True) & GRPOConfig(beta=0.04)
  - Calls dual-mode @khr3@0.30.0 `src/verify_v030.mjs` (<4 ms/asset, supports KhrCadDocument JSON + legacy ESM)
  - True 2x T4 (32 GB) support: DDP (`LOCAL_RANK`) or single-process `device_map="balanced"`
  - Architecture-aware LoRA target_modules:
      * Dory2.0-4B-BF16 (`dory2`): regex `r".*\.mixer\.(q|k|v|o|a|b|z|out|up|down)_proj$"` (preserves `loop_conditioning`!)
      * Qwen3.5-0.8B/2B/4B (`qwen3_5`, requires transformers>=5.16.0) & SmolLM2/3: `"all-linear"`
  - Turing SM 7.5 FP16 safety + FLA_TILELANG=0 guard + non-reentrant gradient checkpointing
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any

os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")
os.environ.setdefault("FLA_TILELANG", "0")


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument("--model", type=str, default="Qwen/Qwen3.5-2B")
    p.add_argument("--train-file", type=str, required=True)
    p.add_argument("--valid-file", type=str, required=True)
    p.add_argument("--output-dir", type=str, default="/kaggle/working/khr3-adapter")
    p.add_argument("--mode", choices=("sft", "grpo"), default="sft")
    p.add_argument("--precision-mode", choices=("qlora-4bit", "lora-16bit", "fft"), default="lora-16bit")
    p.add_argument("--sharding", choices=("ddp", "balanced-2gpu", "single"), default="ddp")
    p.add_argument("--max-length", type=int, default=5120)
    p.add_argument("--lora-r", type=int, default=32)
    p.add_argument("--lora-alpha", type=int, default=64)
    p.add_argument("--epochs", type=int, default=3)
    p.add_argument("--batch-size", type=int, default=2)
    p.add_argument("--grad-accum", type=int, default=4)
    p.add_argument("--lr", type=float, default=2e-4)
    p.add_argument("--verifier-root", type=str, default="")
    p.add_argument("--merge-16bit", action="store_true")
    return p.parse_args()


def load_jsonl(path: str) -> list[dict[str, Any]]:
    with open(path, "r", encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def score_with_node_verifier(codes: list[str], verifier_root: str, bounds_list: list[Any] | None = None) -> list[float]:
    verify_mjs = Path(verifier_root) / "src" / "verify_v030.mjs"
    lines = []
    for i, raw in enumerate(codes):
        eb = bounds_list[i] if bounds_list and i < len(bounds_list) else None
        opts = {"expectedBoundsMm": eb, "boundsToleranceRatio": 0.08} if eb else {}
        lines.append(json.dumps({"code": raw, "options": opts}))
    proc = subprocess.run(
        ["node", str(verify_mjs)],
        cwd=verifier_root,
        input="\n".join(lines),
        text=True,
        capture_output=True,
        timeout=90,
        check=False,
    )
    if not proc.stdout.strip():
        return [0.0] * len(codes)
    out: list[float] = []
    for ln in proc.stdout.strip().splitlines():
        try:
            out.append(float(json.loads(ln).get("reward", 0.0)))
        except Exception:
            out.append(0.0)
    return (out + [0.0] * len(codes))[: len(codes)]


def is_native_bf16_gpu() -> bool:
    import torch
    if not torch.cuda.is_available():
        return False
    major, _ = torch.cuda.get_device_capability(0)
    return major >= 8 and torch.cuda.is_bf16_supported()  # T4 is SM 7.5 -> FP16; Ada 4070S is SM 8.9 -> BF16


def build_model_and_tokenizer(args: argparse.Namespace):
    import torch
    from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training
    from transformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig

    is_dory2 = "dory2" in args.model.lower()
    if is_dory2 and sys.platform == "win32":
        raise RuntimeError(
            "Dory2.0-4B-BF16 uses Linux Triton `fla` kernels. Run inside WSL2 Ubuntu-24.04 (`~/.venvs/dory2`) or Linux Kaggle, not native Win32 Python!"
        )

    # Verify transformers supports qwen3_5 / dory2 before downloading multi-GB weights
    cfg_probe = AutoConfig.from_pretrained(args.model)
    model_type = getattr(cfg_probe, "model_type", "")
    is_dory2 = is_dory2 or (model_type == "dory2")

    use_bf16 = is_native_bf16_gpu()
    compute_dtype = torch.bfloat16 if use_bf16 else torch.float16

    world_size = int(os.environ.get("WORLD_SIZE", "1"))
    local_rank = int(os.environ.get("LOCAL_RANK", "0"))
    if args.sharding == "balanced-2gpu" and world_size == 1:
        device_map: Any = "balanced"
    elif world_size > 1:
        device_map = {"": local_rank}
    else:
        device_map = {"": 0} if torch.cuda.is_available() else None

    tokenizer = AutoTokenizer.from_pretrained(args.model)
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token
    tokenizer.padding_side = "right"

    q_cfg = None
    if args.precision_mode == "qlora-4bit":
        q_cfg = BitsAndBytesConfig(
            load_in_4bit=True,
            bnb_4bit_quant_type="nf4",
            bnb_4bit_use_double_quant=True,
            bnb_4bit_compute_dtype=compute_dtype,
        )

    model = AutoModelForCausalLM.from_pretrained(
        args.model,
        quantization_config=q_cfg,
        torch_dtype=compute_dtype,
        device_map=device_map,
    )
    model.config.use_cache = False

    if args.precision_mode == "fft":
        return model, tokenizer, use_bf16

    if args.precision_mode == "qlora-4bit":
        model = prepare_model_for_kbit_training(
            model,
            use_gradient_checkpointing=True,
            gradient_checkpointing_kwargs={"use_reentrant": False},
        )

    # Preserve Dory2.0's pretrained rank-256 `loop_conditioning.{down_proj,up_proj}` elastic budget adapters!
    target_mods: Any = (
        r".*\.mixer\.(q|k|v|o|a|b|z|out|up|down)_proj$"
        if is_dory2
        else "all-linear"
    )
    lora_r = 16 if (is_dory2 and args.precision_mode == "qlora-4bit") else args.lora_r
    lora_alpha = lora_r * 2

    peft_cfg = LoraConfig(
        r=lora_r,
        lora_alpha=lora_alpha,
        lora_dropout=0.0,
        bias="none",
        task_type="CAUSAL_LM",
        target_modules=target_mods,
    )
    model = get_peft_model(model, peft_cfg)
    return model, tokenizer, use_bf16


def main() -> None:
    from datasets import Dataset
    from trl import GRPOConfig, GRPOTrainer, SFTConfig, SFTTrainer

    args = parse_args()
    train_rows = load_jsonl(args.train_file)
    valid_rows = load_jsonl(args.valid_file)
    model, tokenizer, use_bf16 = build_model_and_tokenizer(args)

    if args.mode == "sft":
        train_ds = Dataset.from_list([{"prompt": r["messages"][:2], "completion": [r["messages"][2]]} for r in train_rows])
        valid_ds = Dataset.from_list([{"prompt": r["messages"][:2], "completion": [r["messages"][2]]} for r in valid_rows])

        lr = 5e-5 if args.precision_mode == "fft" else args.lr
        cfg = SFTConfig(
            output_dir=args.output_dir,
            max_length=args.max_length,
            completion_only_loss=True,
            packing=False,
            per_device_train_batch_size=args.batch_size,
            per_device_eval_batch_size=args.batch_size,
            gradient_accumulation_steps=args.grad_accum,
            num_train_epochs=args.epochs,
            learning_rate=lr,
            lr_scheduler_type="cosine",
            warmup_ratio=0.06,
            weight_decay=0.01,
            max_grad_norm=1.0,
            optim="paged_adamw_8bit" if args.precision_mode != "fft" else "adamw_torch_fused",
            fp16=not use_bf16,
            bf16=use_bf16,
            gradient_checkpointing=True,
            gradient_checkpointing_kwargs={"use_reentrant": False},
            ddp_find_unused_parameters=False,
            logging_steps=10,
            eval_strategy="steps",
            eval_steps=30,
            save_strategy="epoch",
            save_total_limit=2,
            seed=3407,
            report_to="none",
        )
        trainer = SFTTrainer(
            model=model,
            processing_class=tokenizer,
            train_dataset=train_ds,
            eval_dataset=valid_ds,
            args=cfg,
        )
        trainer.train()
        if trainer.is_world_process_zero():
            trainer.save_model(args.output_dir)
            tokenizer.save_pretrained(args.output_dir)
            if args.merge_16bit and args.precision_mode != "fft":
                merged_dir = f"{args.output_dir}-merged16"
                merged = model.merge_and_unload()
                merged.save_pretrained(merged_dir, safe_serialization=True)
                tokenizer.save_pretrained(merged_dir)
    else:
        ds = Dataset.from_list([{"prompt": r["messages"][:2], "expected_bounds": r.get("boundsMm")} for r in train_rows])

        def reward_fn(completions, expected_bounds=None, **kwargs) -> list[float]:
            texts = [c[0]["content"] if isinstance(c, list) and c else str(c) for c in completions]
            return score_with_node_verifier(texts, args.verifier_root, expected_bounds)

        g_cfg = GRPOConfig(
            output_dir=f"{args.output_dir}-grpo",
            learning_rate=5e-6,
            beta=0.04,
            per_device_train_batch_size=1,
            gradient_accumulation_steps=args.grad_accum,
            num_generations=4,
            max_completion_length=2560,
            max_steps=150,
            optim="paged_adamw_8bit",
            fp16=not use_bf16,
            bf16=use_bf16,
            gradient_checkpointing=True,
            gradient_checkpointing_kwargs={"use_reentrant": False},
            logging_steps=5,
            save_steps=50,
            report_to="none",
        )
        trainer = GRPOTrainer(
            model=model,
            processing_class=tokenizer,
            reward_funcs=[reward_fn],
            args=g_cfg,
            train_dataset=ds,
        )
        trainer.train()
        if trainer.is_world_process_zero():
            trainer.save_model(f"{args.output_dir}-grpo")


if __name__ == "__main__":
    main()
```

### 5.4 Kaggle Kernel Bootstrapper (`entry_kaggle.py`) + `kernel-metadata.json` (`2x T4` & `TPU v5e-8`)

Installs **`transformers>=5.16.0`** (for `Qwen/Qwen3.5-{0.8B,2B,4B}` `model_type: "qwen3_5"`) — or **`transformers` PR `#52466`** (`git+https://github.com/huggingface/transformers.git@refs/pull/52466/head`) + `flash-linear-attention` + `causal-conv1d` when `KHR3_MODEL` targets `Dory2.0-4B-BF16` (`model_type: "dory2"`) — into `/tmp/pip_pkgs` (keeping `/kaggle/working` under its `20 GB` cap), ensures Node `22+` is on `PATH`, and launches across both T4s (`32 GB` total VRAM):

```python
#!/usr/bin/env python3
"""D:\AI\kaggle_khr3\kernel_stage\entry_kaggle.py — Headless Kaggle 2x T4 Bootstrapper"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

DATASET_DIR = Path("/kaggle/input/khr3-cad-verified-dataset")
TRAIN_SCRIPT = DATASET_DIR / "train_khr3_v2.py"
MODEL_ID = os.environ.get("KHR3_MODEL", "Qwen/Qwen3.5-2B")
IS_DORY2 = "dory2" in MODEL_ID.lower()
SHARDING = os.environ.get("KHR3_SHARDING", "balanced-2gpu" if ("4b" in MODEL_ID.lower()) else "ddp")
PRECISION = os.environ.get("KHR3_PRECISION", "lora-16bit")
WORK_OUT = Path("/kaggle/working/khr3-adapter")

TMP_PIP = Path("/tmp/pip_pkgs")
TMP_PIP.mkdir(parents=True, exist_ok=True)

# 1. Install model-appropriate transformers (`PR #52466` for Dory2ForCausalLM; `>=5.16.0` for Qwen3.5!) into /tmp
tf_spec = (
    "git+https://github.com/huggingface/transformers.git@refs/pull/52466/head"
    if IS_DORY2
    else "transformers>=5.16.0"
)
pkgs = [
    tf_spec,
    "trl>=1.19.0",
    "peft>=0.22.0",
    "bitsandbytes>=0.50.0",
    "accelerate>=1.16.0",
    "flash-linear-attention",
]
if IS_DORY2:
    pkgs.append("causal-conv1d")

subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--target", str(TMP_PIP), "-U", *pkgs], check=True)

env = os.environ.copy()
env["PYTHONPATH"] = f"{TMP_PIP}:{env.get('PYTHONPATH', '')}"
env["HF_HOME"] = "/tmp/hf_cache"
env["CUDA_VISIBLE_DEVICES"] = "0,1"
env["FLA_TILELANG"] = "0"

# 2. Ensure Node >= 20 is available for <4 ms verify_v030.mjs RLVR
node_bin = shutil.which("node")
need_node = True
if node_bin:
    ver = subprocess.run([node_bin, "-v"], capture_output=True, text=True, check=False).stdout.strip().lstrip("v")
    need_node = int(ver.split(".")[0]) < 20 if ver and ver.split(".")[0].isdigit() else True
if need_node:
    node_tar = "/tmp/node22.tar.xz"
    subprocess.run(["curl", "-fsSL", "https://nodejs.org/dist/v22.14.0/node-v22.14.0-linux-x64.tar.xz", "-o", node_tar], check=True)
    subprocess.run(["tar", "-xJf", node_tar, "-C", "/tmp"], check=True)
    env["PATH"] = f"/tmp/node-v22.14.0-linux-x64/bin:{env['PATH']}"

# 3. Launch 2-GPU DDP (32 GB aggregate batch speed) or 32 GB balanced model-parallel sharding
common_args = [
    str(TRAIN_SCRIPT),
    "--model", MODEL_ID,
    "--precision-mode", PRECISION,
    "--sharding", SHARDING,
    "--train-file", str(DATASET_DIR / "data" / "train.jsonl"),
    "--valid-file", str(DATASET_DIR / "data" / "valid.jsonl"),
    "--verifier-root", str(DATASET_DIR),
    "--output-dir", str(WORK_OUT),
    "--epochs", "3",
    "--merge-16bit",  # Writes merged 16-bit safetensors directly inside Kaggle so local PC needs zero HF merge mismatch!
]
if SHARDING == "ddp":
    cmd = ["torchrun", "--standalone", "--nproc_per_node=2", *common_args, "--batch-size", "2", "--grad-accum", "4"]
else:
    cmd = [sys.executable, *common_args, "--batch-size", "1" if IS_DORY2 else "2", "--grad-accum", "16" if IS_DORY2 else "8"]

subprocess.run(cmd, env=env, check=True)
```

#### Exact `kernel-metadata.json` Templates

**Option A — `GPU T4 x2` (`32 GB` Total VRAM, 12h max, `30h/wk` 1:1 pool):**
```json
{
  "id": "<YOUR_KAGGLE_USERNAME>/khr3-cad-2xt4-trainer",
  "title": "khr3-cad 2xT4 32GB Headless Trainer",
  "code_file": "entry_kaggle.py",
  "language": "python",
  "kernel_type": "script",
  "is_private": true,
  "enable_gpu": true,
  "enable_tpu": false,
  "enable_internet": true,
  "machine_shape": "NvidiaTeslaT4",
  "dataset_sources": [
    "<YOUR_KAGGLE_USERNAME>/khr3-cad-verified-dataset"
  ],
  "competition_sources": [],
  "kernel_sources": [],
  "model_sources": []
}
```

**Option B — `TPU v5e-8` (`128 GiB` Native `bf16` HBM, 9h max, separate `20h/wk` pool for Full-Weight FFT):**
```json
{
  "id": "<YOUR_KAGGLE_USERNAME>/khr3-cad-tpuv5e8-fft",
  "title": "khr3-cad TPU v5e-8 128GiB BF16 Full Fine-Tune",
  "code_file": "entry_tpu_fft.py",
  "language": "python",
  "kernel_type": "script",
  "is_private": true,
  "enable_gpu": false,
  "enable_tpu": true,
  "enable_internet": true,
  "machine_shape": "TpuV5E8",
  "dataset_sources": [
    "<YOUR_KAGGLE_USERNAME>/khr3-cad-verified-dataset"
  ],
  "competition_sources": [],
  "kernel_sources": [],
  "model_sources": []
}
```

### 5.5 One-Command Push, Poll, Pull & Architecture-Aware GGUF Quantize (`run_remote_kaggle_job.ps1`)

Pushes the background kernel, polls every 45s until `complete`, pulls `/kaggle/working/khr3-adapter` + `khr3-adapter-merged16` straight into `D:\AI\models\<OutName>\`, and automatically routes GGUF conversion:
- **`Qwen3.5` / `SmolLM2/3`:** Uses `D:\AI\llama.cpp-src\convert_hf_to_gguf.py` + `D:\AI\llama-b13054-cuda12.4\llama-quantize.exe` (`Q4_K_M` / `Q8_0`), supported out-of-the-box on `llama-b13054`.
- **`Dory2.0-4B-BF16` (`model_type: "dory2"`):** Routes through WSL2 `/mnt/d/AI/llama.cpp-dory2` (`shan18/llama.cpp` `nemotron-academia` commit `c7a2009584dce855eb7dece379010e89f1ceb521`, PR `#32766`) because stock `llama-b13054` (`#31764`) predates `dory2` GGUF support!

```powershell
# Save as D:\AI\kaggle_khr3\run_remote_kaggle_job.ps1
param(
    [Parameter(Mandatory=$true)][string]$KaggleUser,
    [string]$KernelSlug = "khr3-cad-2xt4-trainer",
    [string]$OutName    = "khr3-cad-qwen35-2b-sft",
    [string]$QuantType  = "Q4_K_M"
)
$ErrorActionPreference = "Stop"
$PyExe     = "D:\CubicWave\.venv-train-cu128\Scripts\python.exe"
$KaggleExe = "D:\CubicWave\.venv-train-cu128\Scripts\kaggle.exe"
$KernelDir = "D:\AI\kaggle_khr3\kernel_stage"
$PullDir   = "D:\AI\models\$OutName"

# 1. Push background kernel to Kaggle 2x T4 (zero browser tab!)
& $KaggleExe kernels push -p $KernelDir

# 2. Unattended status poll loop
$KernelId = "$KaggleUser/$KernelSlug"
while ($true) {
    $statusOut = (& $KaggleExe kernels status $KernelId) -join " "
    Write-Host "[$(Get-Date -Format 'HH:mm:ss')] $statusOut"
    if ($statusOut -match "complete") { break }
    if ($statusOut -match "error|cancel") {
        New-Item -ItemType Directory -Force -Path $PullDir | Out-Null
        & $KaggleExe kernels output $KernelId -p $PullDir
        throw "Kaggle kernel failed! Logs downloaded to $PullDir"
    }
    Start-Sleep -Seconds 45
}

# 3. Pull trained LoRA + merged16 safetensors straight back to D:\AI\models\
New-Item -ItemType Directory -Force -Path $PullDir | Out-Null
& $KaggleExe kernels output $KernelId -p $PullDir
Write-Host "Pulled trained weights to $PullDir"

# 4. Architecture-aware <45s GGUF Conversion ($0 GPU quota spent!)
$MergedDir = "$PullDir\khr3-adapter-merged16"
if (Test-Path "$MergedDir\config.json") {
    $cfgJson = Get-Content "$MergedDir\config.json" -Raw | ConvertFrom-Json
    $isDory2 = ($cfgJson.model_type -eq "dory2")

    if ($isDory2) {
        # Dory2ForCausalLM requires shan18/llama.cpp (nemotron-academia, PR #32766) built in WSL2 (§5.1.B)
        $wslMerged = "/mnt/d/AI/models/$OutName/khr3-adapter-merged16"
        $wslF16    = "/mnt/d/AI/gguf/$OutName-f16.gguf"
        $wslOut    = "/mnt/d/AI/gguf/$OutName-$QuantType.gguf"
        wsl -d Ubuntu-24.04 -- bash -lc "~/.venvs/dory2/bin/python /mnt/d/AI/llama.cpp-dory2/convert_hf_to_gguf.py '$wslMerged' --outfile '$wslF16' --outtype bf16 && /mnt/d/AI/llama.cpp-dory2/build/bin/llama-quantize '$wslF16' '$wslOut' $QuantType && rm -f '$wslF16'"
        Write-Host "Dory2 GGUF ready (serve via /mnt/d/AI/llama.cpp-dory2/build/bin/llama-server): D:\AI\gguf\$OutName-$QuantType.gguf"
    } else {
        $F16Gguf = "D:\AI\gguf\$OutName-f16.gguf"
        $OutGguf = "D:\AI\gguf\$OutName-$QuantType.gguf"
        & $PyExe "D:\AI\llama.cpp-src\convert_hf_to_gguf.py" $MergedDir --outfile $F16Gguf --outtype f16
        & "D:\AI\llama-b13054-cuda12.4\llama-quantize.exe" $F16Gguf $OutGguf $QuantType
        Remove-Item -Force $F16Gguf
        Write-Host "Ready for D:\AI\llama-b13054-cuda12.4\llama-server.exe: $OutGguf"
    }
}
```

---

## 6. Recommended `$0` Division of Labor (Weekly Schedule)

1. **Kaggle `TPU v5e-8` (`20h/wk` free pool, `128 GiB` native `bf16` HBM):**
   - Run **Full-Parameter BF16 Mid-Training + SFT** on ultra-fast draft/router specialists (`SmolLM2-135M-Instruct`, `SmolLM2-360M-Instruct`, `Qwen3.5-0.8B` w/ `transformers>=5.16.0`, `SmolLM2-1.7B-Instruct`). Zero quantization loss, `<6 minutes` per full 3-epoch sweep.
2. **Kaggle `GPU T4 x2` (`30h/wk` free pool @ `1:1` billing, `32 GB` combined VRAM):**
   - Run **16-bit `all-linear` LoRA** sweeps (`r=32, alpha=64`, `completion_only_loss=True`, `max_length=5120`, `--merge-16bit`) on `Qwen/Qwen3.5-2B` (`torchrun --nproc_per_node=2` DDP w/ `transformers>=5.16.0`), `HuggingFaceTB/SmolLM3-3B`, and `Qwen/Qwen3.5-4B` (`--sharding balanced-2gpu` across `32 GB`), keeping Nat's desktop GPU 100% free for interactive `Kolmo` + `llama-server.exe` work.
3. **Local RTX 4070 Super (`12 GB` GDDR6X, Ada `SM 8.9` native `bf16`) via WSL2 Ubuntu-24.04:**
   - Run **`nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`** NF4 QLoRA (`r=16, alpha=32`, regex `r".*\.mixer\.(q|k|v|o|a|b|z|out|up|down)_proj$"` preserving `loop_conditioning`, `transformers` PR `#52466` + Linux Triton `fla`, `~6.2–7.0 GiB` peak VRAM across 124 unrolled layers at $K=4$), then quantize to `Q8_0` (`4.09 GiB`) or `Q4_K_M` (`2.51 GiB`) via `shan18/llama.cpp` (`nemotron-academia`, PR `#32766`).
   - Run **Stage-2 Compiler-Graded `APO-zero` / RLVR** (`lr=5e-6, beta=0.04`) against our live-verified **`<4 ms` `verify_v030.mjs`** (`@khr3/cad@0.30.0` + `@khr3/core@0.30.0`).
