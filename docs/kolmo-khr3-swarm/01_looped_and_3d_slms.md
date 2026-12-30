# 01 — Looped, Diffusion & 3D-as-Code SLMs for 12 GB VRAM (`@khr3/cad` + `Kolmo`)

**Hardware & Environment Baseline (Verified Locally on Disk, Dec 30, 2026):**
- **Host:** Windows 11 x64 · AMD Ryzen 7 9800X3D · 64 GB DDR5 RAM · **NVIDIA GeForce RTX 4070 SUPER (`11.99 GiB` / `12,282 MiB` VRAM, Ada Lovelace `sm_89`)**
- **Native Compilers:** Visual Studio 18 Community (`C:\Program Files\Microsoft Visual Studio\18\Community`), CMake (`C:\Program Files\CMake\bin\cmake.exe`), CUDA Toolkit 12.8 (`C:\Program Files\NVIDIA GPU Computing Toolkit\CUDA\v12.8\bin\nvcc.exe`)
- **Linux Subsystem:** WSL2 `Ubuntu-24.04` (installed, version 2)
- **Existing Local Inference Binary:** `D:\AI\llama-b13054-cuda12.4\llama-server.exe` (`build 13054`, commit `999c3ff8f` / PR `#31764`, built Dec 7, 2026)
- **Existing Python CUDA Venv:** `D:\CubicWave\.venv-train-cu128\Scripts\python.exe` — Python `3.12.11`, PyTorch `2.11.0+cu128`, `transformers 4.57.6`, `peft 0.22.0`, `trl 1.19.0`, `bitsandbytes 0.50.2`, `accelerate 1.16.0` (`triton`, `unsloth`, `vllm` not installed on native Windows)
- **Target Workload:** Emit Kolmogorov-minimal procedural 3D + physics recipes (`250–650` tokens of YAML, JSON, or Python DSL) compiling in `< 5 ms` via `@khr3/cad@0.30.0` + `@pinkaphant/kolmo@0.32.0` across 6 domains: **cars, pew-pew launchers, marina boats, planes/helicopters, roadside junk, and foliage**.

---

## 1. Executive Verdict & Master Comparison Matrix

For Kolmogorov-minimal `@khr3/cad` generation on a 12 GB RTX 4070 Super, **latent-recurrent looped hybrids (`Dory2.0-4B`) and linear-attention hybrids (`Qwen3.5-2B/4B`, `SmolLM2-135M`/`SmolLM3-3B`) decisively beat verbose 20K-token Three.js coders, discrete diffusion LMs, and 35B generalists**:

1. **Primary Reasoning & Recipe Generator (`4B`, Zero-Thought Latent Compute):** **`nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16` / `-GGUF`** (`OpenMDW-1.1`, commercial-permissive). Running $K=2$ latent loops thinks *in hidden state* rather than burning 4,000 `<think>` tokens, cutting output token count by **34%–44%** while boosting LiveCodeBench v6 from `57.8` ($K=1$) to `72.8` ($K=2$) / `77.4` ($K=4$). Because only **6 of its 52 physical layers are `full_attention`** (the rest are Gated DeltaProduct linear attention + ReLU² MLP), `last_loop` FP16 KV cache costs only **24 KiB/token (`768 MiB` at 32K context)** — allowing even **full unquantized `BF16.gguf` (`7.68 GiB`)** or **`Q8_0` (`4.09 GiB`)** to run 100% inside 12 GB VRAM.
2. **Primary Fast Local Fine-Tune & Vision-to-Recipe Workhorse (`0.8B / 2B / 4B`):** **`Qwen/Qwen3.5-4B` & `Qwen/Qwen3.5-2B`** (`Apache-2.0`). Stock architecture behind `Sandflow/dust-research-v1-2b/4b` (which scored `0.627` / `0.663` F@2% on Nat's local `D:\AI\sandflow-bench\RESULTS_v7.txt`, beating Claude Opus 5.5 at `0.625` and `Qwen4-35B-A3B` CubicWave v7 at `0.396`), **without** Sandflow's non-commercial `CC-BY-NC-4.0` license trap. Runs today on Nat's existing `llama-b13054` binary (`2.55 GiB` `Q4_K_M`, `32 KiB/tok` KV cache).
3. **Ultra-Fast Micro-Specialist / Sub-Second Batch Mutator (`135M – 3B`):** **`HuggingFaceTB/SmolLM2-135M-Instruct`** (`256.6 MB` BF16, already wired in `D:\MangosteenTV\training\train.py`) or **`Qwen/Qwen3.5-0.8B`** (`507.8 MB` `Q4_K_M`) trained via the **Smol Training Playbook** recipe for `< 150 ms` foliage/junk/stencil variants.
4. **Hard Disqualifications (License & VRAM Traps Caught):**
   - **`Sandflow/dust-research-v1-{2b,4b,9b}`** & **`nvidia/Efficient-DLM-{4B,8B}`** are **`CC-BY-NC-4.0` (Non-Commercial Only)** — illegal to ship commercially or use their weights in commercial asset pipelines.
   - **`nvidia/Nemotron-Labs-Sigma-distill-spec-8B` (`16.82 GiB` BF16)** and **`nvidia/Efficient-DLM-8B` (`15.26 GiB` BF16)** exceed 12 GB VRAM and have **no `llama.cpp`/GGUF runtime**; use **`nvidia/Nemotron-Labs-Sigma-distill-spec-3B` (`7.90 GiB` BF16, Nemotron Open License)** if testing 2-NFE continuous diffusion self-speculation (`2.61×` AR speedup on code).
   - **`ccore/Qwen3.5-4B-GLB-3D-Coder`** (`Apache-2.0`) fits 12 GB VRAM easily (`2.52 GiB` `Q4_K_M`), **but emits 20,000–72,000 tokens of monolithic Three.js HTML per asset** (4–6 min/asset, no `KHR_implicit_shapes` or `KHR_physics_rigid_bodies`) — antithetical to Kolmogorov `< 5 ms` recipes.

| Model / Exact HF Repo ID | Arch Paradigm & Active/Total Params | Exact License & Commercial Status | Disk Weight Size (BF16 / GGUF Quant) | Total VRAM @ 16K–32K Ctx on RTX 4070S (12 GB) | 12 GB Local LoRA / QLoRA Trainable? | Local Serving Runtime (`Windows 11` vs `WSL2`) | Fit for `@khr3/cad` Kolmogorov Recipes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`**<br>`nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF`<br>`niruai/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF` | Looped Hybrid GDP + GQA (`dory2`); 4.12B params; 14 in + $K\times 24$ rec + 14 out (`K=1..4`) | **`OpenMDW-1.1`**<br>Commercial OK (no output restrictions) | BF16: `7.67 GiB`<br>BF16.gguf: `7.68 GiB`<br>Q8_0: `4.09 GiB`<br>Q4_K_M: `2.51 GiB` | **Fits 100% in VRAM:**<br>Q4_K_M+32K: **`3.86 GiB`**<br>Q8_0+32K: **`5.44 GiB`**<br>BF16+32K: **`9.03 GiB`** (`last_loop`) | **Yes (WSL2 QLoRA NF4 `~6.4 GiB`)**; requires `transformers` PR `#52466` or `NeMo AutoModel` + loop checkpointing | `shan18/llama.cpp` (`nemotron-academia`, PR `#32766`) native Win11 CUDA or WSL2; `vllm` fork (`#69214`) in WSL2 | **Tier 1 Winner:** Elastic latent thinking ($K=2..4$), `loop_draft` self-speculation, 34–44% shorter outputs |
| **`nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB`**<br>`nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`<br>`unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF` | Hybrid SWA + Shared-KV (`gemma4`); 8B total / 4B effective; 42 layers (35 SWA + 7 full) | **`OpenMDW-1.1`** (base `Apache-2.0`)<br>Commercial OK | BF16: `14.89 GiB`<br>NV Q4_K_M: `5.76 GiB`<br>UD-Q4_K_XL: `4.71 GiB` | **Fits in Q4/Q6:**<br>UD-Q4_K_XL+32K: **`5.65 GiB`**<br>BF16 (`14.9 GiB`): **OOM** | **Yes (QLoRA NF4 `~6.8 GiB`)** after upgrading `transformers >= 5.5` | Stock `llama-server.exe` (`b13054` Win11) or WSL2 `vllm v0.31+` (+ optional `380 MB` DFlash drafter) | **Strong Tool/Agent Router:** Low TTFT, `80.4` StructEval-T, great conversational workshop co-pilot |
| **`nvidia/Efficient-DLM-8B`**<br>**`nvidia/Efficient-DLM-4B`** | Bidirectional Masked Discrete Diffusion (`EfficientDLM` on `qwen3`, `block_size=32`) | **`CC-BY-NC-4.0`**<br>**NON-COMMERCIAL TRAP** | 8B BF16: `15.26 GiB`<br>4B BF16: `8.22 GiB`<br>(No GGUF) | **8B BF16: OOM** (needs NF4 `~5.8 GiB`)<br>**4B BF16: `~9.6 GiB`** | Custom diffusion loss only (`trust_remote_code`); works in `transformers 4.57.6` | PyTorch `transformers` only (native Win11 or WSL2); no `llama.cpp` | **Do Not Ship:** `CC-BY-NC-4.0` trap + discrete token unmasking breaks strict bracket/numeric coupling |
| **`nvidia/Nemotron-Labs-Sigma-distill-spec-3B`**<br>`nvidia/Nemotron-Labs-Sigma-distill-spec-8B`<br>`nvidia/Nemotron-Labs-Sigma-3B-instruct` | 16-D Continuous Diffusion Draft (`block_size=32`, 2-NFE) + Greedy AR Verifier (`~4.24B` stored for 3B) | **`NVIDIA Nemotron Open Model License`**<br>Commercial OK | 3B-spec BF16: `7.90 GiB`<br>8B-spec BF16: `16.82 GiB`<br>(No GGUF) | **3B-spec BF16: `~9.1 GiB` (Fits!)**<br>**8B-spec BF16: OOM (`>17 GiB`)** | Research custom code (`modeling_nemotron_labs_sigma.py`); dual-head Phased-DMD loss prevents trivial PEFT | PyTorch `transformers 4.57.6` (Win11/WSL2) or patched `SGLang` (WSL2); 4K max ctx | **Best Diffusion Flavor (3B only):** Lossless greedy AR output at `2.61×` code speedup (`AL=7.9–9.2` tok/round) |
| **`Sandflow/dust-research-v1-9b`**<br>**`Sandflow/dust-research-v1-4b`**<br>**`Sandflow/dust-research-v1-2b`** | Multimodal 3D-as-Code (`Qwen3_5ForConditionalGeneration`, `<think>` removed, outputs `sand3d` Python) | **`CC-BY-NC-4.0`**<br>**NON-COMMERCIAL TRAP** (base `Apache-2.0`) | 9B BF16: `17.53 GiB`<br>4B BF16: `9.64 GiB`<br>2B BF16: `5.07 GiB` | 2B BF16: **`~6.3 GiB`**<br>4B BF16: **`~11.1 GiB`** (or Q4 GGUF `~3.8 GiB`)<br>9B BF16: **OOM** (Q4 GGUF `~6.8 GiB`) | Yes (`qwen3_5` stock arch, `transformers >= 5.16`), **but derivative stays NC-tainted!** | `vllm` (WSL2) or convert to GGUF for stock `llama-server.exe` | **Benchmark Reference Only:** Proves 2B/4B beats Opus 5.5 on 3D code, but `CC-BY-NC-4.0` + slow Blender `bpy` |
| **`ccore/Qwen3.5-4B-GLB-3D-Coder`**<br>`prithivMLmods/Qwen3.5-4B-GLB-3D-Coder-GGUF` | `qwen3_5` 4B fine-tuned on `3,918` Three.js HTML + `GLTFExporter` scenes | **`Apache-2.0`**<br>Commercial OK (dataset open too) | FP32/BF16: `16.29 GiB`<br>Q8_0: `4.17 GiB`<br>Q4_K_M: `2.52 GiB`<br>mmproj: `644 MiB` | **Fits easily:**<br>Q4_K_M+32K: **`4.12 GiB`**<br>Q8_0+32K: **`5.77 GiB`** | Yes (cast FP32 safetensors to BF16/NF4 first; `transformers >= 5.16`) | Runs **today** on `D:\AI\llama-b13054-cuda12.4\llama-server.exe` | **Wrong Output Verbosity:** Averages **20K–72K tokens/asset** (monolithic HTML, zero KHR physics) |
| **`Qwen/Qwen3.5-0.8B`** / **`2B`** / **`4B`**<br>(+ `-Base` & `unsloth/Qwen3.5-*-GGUF`) | Hybrid 3:1 Gated DeltaNet + GQA (`qwen3_5`) + native ViT + 1-layer MTP | **`Apache-2.0`**<br>Commercial OK | BF16: `1.63` / `4.24` / `8.68 GiB`<br>Q4_K_M: `0.50` / `1.19` / `2.55 GiB` | **All fit easily:**<br>0.8B Q4+32K: **`1.25 GiB`**<br>2B Q4+32K: **`1.95 GiB`**<br>4B Q8+32K: **`5.80 GiB`** | **Yes!** 0.8B/2B full BF16 LoRA (`3.5–7.8 GiB`); 4B NF4 QLoRA (`~5.6 GiB`) w/ `transformers >= 5.16` | Runs **today** on `D:\AI\llama-b13054-cuda12.4\llama-server.exe` | **Tier 1 SFT Base:** Clean `Apache-2.0` base to train our own Dust-style `@khr3/cad` multimodal coder |
| **`thinkingmachines/Inkling-2-Mini`**<br>`unsloth/Inkling-2-Mini-GGUF`<br>`ggml-org/Inkling-2-Mini-GGUF` | Looped Multimodal MoE (`inkling2_loop`); **26.4B total / 3.4B active (5.4B looped)**; 24 phys $\to$ 48 logical layers (middle 12 $\times 3$), 8/128 experts | **`Apache-2.0`**<br>Commercial OK | NVFP4/MXFP8: `18.78 GiB`<br>Q4_K_M: `15.47 GiB`<br>UD-Q2_K_XL: `8.51 GiB`<br>mmproj: `610 MiB` | **Q4_K_M (`15.5 GiB`): OOM pure VRAM** (needs CPU expert offload `-ot` `~4.5 GiB` VRAM + DDR5).<br>UD-Q2_K_XL: **`~10.4 GiB`** | **No** in 12 GB VRAM (26.4B total weights exceed 12 GB even in 4-bit) | Stock `llama-server.exe` w/ `-ot ".ffn_.*_exps.=CPU"` (Win11) or `UD-Q2_K_XL` pure GPU | **Offline Teacher / Synthesizer:** Frontier SWE/VibeCode (`77.9%`) teacher for distilling `@khr3/cad` datasets locally |
| **`HuggingFaceTB/SmolLM2-135M-Instruct`**<br>`SmolLM2-360M` / `SmolLM3-3B` | Dense GQA Transformer (`llama` / `smollm3`); `135M` / `360M` / `3B` | **`Apache-2.0`**<br>Commercial OK | 135M BF16: `0.25 GiB`<br>3B BF16: `5.73 GiB` | 135M BF16: **`~0.6 GiB`**<br>3B Q4_K_M: **`~2.5 GiB`** | **Yes TODAY** in existing `transformers 4.57.6` on native Win11 (`135M` full FT `< 2.5 GiB`!) | Stock `llama-server.exe`, ONNX/WebGPU, or native PyTorch | **Tier 1 Micro-Generator:** Sub-100 ms procedural clutter/foliage & stencil emitter |

---

## 2. Deep Dive: `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B` (Elastic Latent Recurrence)

### 2.1 Exact Architecture from `config.json` & `model.safetensors.index.json`
Inspected directly from `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16` (released Dec 22, 2026; paper `arXiv:2610.12582`, *"One Model to Loop Them All: Elastic Latent Recurrence for Language Models"*):
- **Stored Parameters & Size:** `774` tensors totaling **`8,232,405,632` bytes (`7.667 GiB` / `4,116,202,816` BF16 parameters)** across 2 shards (`model-00001-of-00002.safetensors` `5,096.97 MB` + `model-00002-of-00002.safetensors` `2,754.15 MB`). Untied embeddings (`vocab_size = 131,072`, `hidden_size = 3,072`, `max_position_embeddings = 262,144`).
- **52 Physical Sub-Layers (`14` Input + `24` Shared Recurrent + `14` Output):**
  Unlike standard transformers where each layer wraps `Attn + MLP`, Dory2.0 follows the Nemotron-H sub-layer layout where each index in `layer_types` (`0..51`) is a single mixer (`linear_attention`, `full_attention`, or `mlp`):
  - **Input Block (`layers[0..13]`, executed $1\times$):** `6 linear_attention` + `6 mlp` + **`2 full_attention`**
  - **Shared Recurrent Block (`layers[14..37]`, executed $K \in \{1, 2, 3, 4\}\times$):** `11 linear_attention` + `10 mlp` + **`3 full_attention`**
  - **Output Block (`layers[38..51]`, executed $1\times$):** `6 linear_attention` + `7 mlp` + **`1 full_attention`**
  - **Effective Logical Depth:** $52$ layers ($K=1$), $76$ layers ($K=2$), $100$ layers ($K=3$), **$124$ layers ($K=4$)**.
- **Sub-Layer Mechanics:**
  - **Gated DeltaProduct (`linear_attention`):** `96` value heads $\times$ `32` dim (`3072`), `8` key heads $\times$ `64` dim (`512`), `conv1d` kernel `4`, **`linear_num_householder = 3`** (rank-3 Householder state transition matrix update per token — far more expressive for state tracking and bracket/coordinate counting than rank-1 Mamba2/DeltaNet). Constant $O(1)$ recurrent state memory with sequence length!
  - **Grouped-Query Attention (`full_attention`):** `24` query heads, `8` KV heads, `head_dim = 128`, FlashAttention-compatible.
  - **FFN (`mlp`):** Non-gated Squared ReLU (`hidden_act = "relu2"`, `3072 -> 12288 -> 3072` via `up_proj` and `down_proj` only).
  - **Elastic Loop Conditioning & Input Injection:** Each recurrent pass $i \in \{1..K\}$ mixes back the input block's representation $h^{\text{in}}$ (`model.loop_seam.input_mix`, `entry_norm`, `entry_gamma`, `entry_beta`, `exit_gate`) and modulates every recurrent layer via a rank-256 loop adapter (`loop_conditioning.{down_proj, up_proj, adapter_gate, beta_head, gamma_head, gate_head}`) conditioned on $(i, K)$.

### 2.2 Byte-Exact 12 GB VRAM Math (`per_loop` vs `last_loop` KV Cache)
Because only `full_attention` layers allocate an $O(T)$ KV cache:
- At $K=1$ (or **any $K \in \{1..4\}$ with `recurrent_kv_cache_mode = "last_loop"`**): only $2 + 3 + 1 = \mathbf{6}$ `full_attention` caches exist.
- At $K=4$ with default `recurrent_kv_cache_mode = "per_loop"`: $2 + (4 \times 3) + 1 = \mathbf{15}$ `full_attention` caches exist ($15 / 6 = \mathbf{2.50\times}$ attention KV memory, matching NVIDIA's benchmark figure).
- **Per-Token FP16 Attention KV Footprint:**
  $$\text{KV}_{\text{last\_loop}} = 6 \times 2 \times 8 \times 128 \times 2\text{ B} = \mathbf{24,576\text{ B/tok}} = \mathbf{24\text{ KiB/tok}}$$
  $$\text{KV}_{\text{per\_loop, }K=4} = 15 \times 2 \times 8 \times 128 \times 2\text{ B} = \mathbf{61,440\text{ B/tok}} = \mathbf{60\text{ KiB/tok}}$$
- **Fixed GDP Linear-Attention Recurrent State (sequence-length invariant):**
  Even keeping distinct states across all $6 + 4(11) + 6 = 56$ linear-attention passes, each pass holds a `[96, 32, 64]` FP16/FP32 matrix + conv4 buffer $\approx 0.4$–$0.8\text{ MiB/pass}$ $\implies$ **`22–45 MiB` total fixed state**, whether context is `2K` or `256K`!

| Checkpoint / Quantization Repo | Weight Footprint | KV Cache @ `32,768` Ctx (`last_loop` / `per_loop K=4`) | Compute + CUDA Context Overhead | **Total VRAM on RTX 4070 Super (`11.99 GiB`)** |
| :--- | :---: | :---: | :---: | :---: |
| `niruai/.../Dory2.0-4B-Q4_K_M.gguf` | `2.51 GiB` (`2,569 MB`) | `0.75 GiB` / `1.88 GiB` | `~0.60 GiB` | **`3.86 GiB` (`last_loop`)** / `4.99 GiB` (`per_loop`) |
| `maternion/.../Dory2.0-4B-Q6_K_XL.gguf` | `3.38 GiB` (`3,456 MB`) | `0.75 GiB` / `1.88 GiB` | `~0.60 GiB` | **`4.73 GiB` (`last_loop`)** / `5.86 GiB` (`per_loop`) |
| `niruai/.../Dory2.0-4B-Q8_0.gguf` | `4.09 GiB` (`4,183 MB`) | `0.75 GiB` / `1.88 GiB` | `~0.60 GiB` | **`5.44 GiB` (`last_loop`)** / `6.57 GiB` (`per_loop`) |
| `nvidia/.../Dory2.0-4B-BF16.gguf` | `7.68 GiB` (`7,862 MB`) | `0.75 GiB` / `1.88 GiB` | `~0.60 GiB` | **`9.03 GiB` (`last_loop`)** / `10.16 GiB` (`per_loop`) |

> **Hardware Note on `NVFP4` (`nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4` / `-NVFP4-GGUF`):** `NVFP4` targets Blackwell (`sm_100`/`sm_120`) hardware block-scaled FP4 tensor cores. On Nat's **RTX 4070 Super (Ada Lovelace `sm_89`, `504 GB/s` GDDR6X)**, use **`Q8_0` (`4.09 GiB`)** or **`Q6_K_XL` (`3.38 GiB`)** (or full **`BF16.gguf`**) in `llama.cpp` for native `dp4a`/FP16 tensor-core throughput without software FP4 unpacking overhead.

### 2.3 Latency, Tokens/Sec & Self-Speculative (`loop_draft`) Tradeoffs
On RTX 4070 Super (`504 GB/s` bandwidth), raw per-token decode speed scales inversely with total executed layers ($14 + 24K + 14$), **but total wall-clock time per asset drops or stays flat at $K=2$** because latent loops compress verbose CoT tokens:

| Loop Setting | Executed Layers / Token | Est. Raw Decode Speed on RTX 4070S (`Q8_0` / `Q4_K_M`) | Avg Output Token Reduction (NVIDIA Eval) | LiveCodeBench v6 / SWE-bench Verified / IFBench | Net Wall-Clock Latency for a 450-tok `@khr3/cad` Recipe |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`K=1`** (Fast draft / simple props) | `52` (`1.00×` compute) | `~95 / ~135 tok/s` | Baseline (`0%`) | `57.8` / `47.1` / `67.0` | **~3.3 – 4.7 s** (use for roadside junk, simple foliage) |
| **`K=2`** (**Default Sweet Spot**) | `76` (`1.46×` compute) | `~65 / ~92 tok/s` | **`-34%` fewer tokens** | **`72.8` / `61.5` / `72.7`** (beats `Qwen3.5-9B`!) | **~3.2 – 4.5 s** (**Lower cost/time per solved task on 10/13 benchmarks**) |
| **`K=4` (`last_loop`)** (Hard assemblies) | `124` (`2.38×` compute) | `~40 / ~56 tok/s` | **`-44%` fewer tokens** | **`77.4` / `65.5` / `76.0`** (rivals `26B–35B` MoEs) | **~4.5 – 6.3 s** (use for articulated cars, heli rotors, breakaway launchers) |
| **`K=4` + `loop_draft` (`draft_loops=1, spec=3`)** | Draft `52`, batch-verify `124` | `~62–78 effective tok/s` (vLLM WSL2) | **`-44%` fewer tokens** | Lossless match to `K=4` | **~3.5 – 4.5 s** (requires WSL2 `vllm` fork `#69214`; not yet in `llama.cpp#32766`) |

### 2.4 Custom Modeling Files & `transformers` / `peft` LoRA Trainability in 12 GB VRAM
1. **No Remote `.py` Files in HF Repo:** `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16` ships **zero `.py` files** and no `auto_map` in `config.json` (`"architectures": ["Dory2ForCausalLM"]`, `"model_type": "dory2"`).
   - Verified locally: Nat's current `D:\CubicWave\.venv-train-cu128` (`transformers 4.57.6`) returns `CONFIG_MAPPING['dory2'] -> MISSING`.
   - To load `Dory2ForCausalLM` for training, use **WSL2 Ubuntu-24.04** with either:
     - **NVIDIA NeMo AutoModel** (`github.com/NVIDIA-NeMo/Automodel`, class `nemo_automodel.components.models.dory2`, official recipes in `examples/llm_finetune/dory2/`), or
     - **Hugging Face `transformers` PR `#52466`** (`modeling_dory2.py`) + `flash-linear-attention` (Triton chunked Gated DeltaProduct kernels — **requires Linux/WSL2**, as native Windows lacks Triton).
2. **Exact `peft` LoRA `target_modules` (Verified from `model.safetensors.index.json`):**
   - Full-attention & GDP linear-attention projections share `model.layers.{0..51}.mixer.*`, while ReLU² MLPs use `up_proj`/`down_proj` (there is **no `gate_proj`**):
     ```python
     target_modules = [
         "q_proj", "k_proj", "v_proj", "o_proj",          # full_attention + GDP q/k/v
         "a_proj", "b_proj", "z_proj", "out_proj",        # GDP Householder gate & output projections
         "up_proj", "down_proj",                          # ReLU^2 MLP (and loop_conditioning if desired)
     ]
     ```
   - *Tip:* Exclude `loop_conditioning.{down_proj,up_proj}` (or explicitly target `"mixer.up_proj"`, `"mixer.down_proj"` via regex `r".*\.mixer\.(q|k|v|o|a|b|z|out|up|down)_proj$"`) so you preserve Dory2.0's pretrained $(i, K)$ elastic loop-budget conditioning across $K=1..4$!
3. **The 12 GB VRAM BPTT Trap & How to Fit It Cleanly:**
   - Although weights are only `4.12B`, training at $K=4$ unrolls the recurrent block 4 times (**124 effective layers in the autograd graph**), multiplying activation memory by `~2.4×` relative to a static 4B model!
   - **Full BF16 FT:** `> 49 GiB` (impossible).
   - **BF16 LoRA (`8.23 GB` base):** Tight (`~10.8–11.9 GiB`), risks OOM at `seq_len > 2048` with $K=4$.
   - **4-bit NF4 QLoRA in WSL2 (**Recommended 12 GB Recipe**):**
     - Base NF4 weights: **`~2.45 GiB`**
     - LoRA `r=16, alpha=32` on `mixer.*` (`~42M` trainable params, shared across loops!) + 8-bit `paged_adamw_8bit` states: **`~0.35 GiB`**
     - Per-loop gradient checkpointing (`seq_len = 4096`, `micro_batch_size = 1`, `grad_accum = 16`, $K \in \{1,2,3,4\}$ sampled per step per Elastic Latent Recurrence): **`~3.4–4.2 GiB`**
     - **Peak Training VRAM: `~6.2 – 7.0 GiB`** (leaves `~5 GiB` safety headroom on RTX 4070 Super!).
   - **Clean GGUF Merge & Export:** Because shared recurrent weights (`layers.14..37`) are stored **once** in `safetensors`, `model.merge_and_unload()` writes standard 52-layer Dory2 safetensors that convert directly via `convert_hf_to_gguf.py` on `shan18/llama.cpp` (`nemotron-academia`).

---

## 3. Evaluation of All Other Candidate Architectures (Through Dec 2026)

### 3.1 `NVIDIA-Nemotron-3.5-Bolt-E4B` (`-4GB`, `-BF16`, `unsloth/...-GGUF`)
- **Repos & License:** `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB` (`Nemotron-3.5-Bolt-E4B-Q4_K_M.gguf` `5,894.1 MB`), `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16` (`15,146.7 MB` + `105.0 MB` `model-frozen-shared-kv.safetensors`), `unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF` (`UD-Q4_K_XL` `4,826.1 MB` + `dflash-...-Q8_0.gguf` `380.4 MB`). License: **`OpenMDW-1.1`** (post-trained via NeMo RL GRPO from `google/gemma-4-E4B-it` `Apache-2.0`).
- **Non-Standard Mechanics:** `Gemma4ForConditionalGeneration` (`8B` total / `4B` effective params, `42` layers = `35` sliding-window-512 layers + `7` full-attention layers, `num_kv_shared_layers = 18` frozen KV reuse, `2` KV heads $\times$ `256` head_dim). Tiny KV cache (`~14 KiB/tok` beyond window 512).
- **Verdict for Kolmo:** Runs **out of the box** on Windows 11 `llama-server.exe` (`~5.65 GiB` VRAM at 32K ctx with `UD-Q4_K_XL`) and excels at structured JSON/tool-calling (`StructEval-T = 80.40`, `IHEval = 84.79`), making it an elite low-TTFT interactive Studio command router — though `Dory2.0-4B` ($K=2..4$) is substantially stronger on hard spatial/math reasoning and coding (`AIME25 94.6`, `LiveCodeBench v6 77.4`).

### 3.2 Diffusion & Hybrid Self-Speculative Code SLMs (`Efficient-DLM` vs `Nemotron-Labs-Sigma`)
1. **`nvidia/Efficient-DLM-8B` (`15.26 GiB`) & `nvidia/Efficient-DLM-4B` (`8.22 GiB`) (`arXiv:2512.14067`):**
   - Block-wise bidirectional LLaDA-style discrete masked diffusion (`block_size = 32`, `36` `qwen3` layers, `trust_remote_code=True`, loads in Nat's existing `transformers 4.57.6`).
   - **Disqualified on two counts:** (a) **`CC-BY-NC-4.0` non-commercial license**; (b) `8B` BF16 OOMs 12 GB VRAM (`15.26 GiB` weights, no GGUF runtime), and parallel discrete unmasking without an AR verification head causes occasional bracket/indent or correlated-coordinate mismatches in strict CAD code.
2. **`nvidia/Nemotron-Labs-Sigma-distill-spec-3B` (`7.90 GiB` BF16) & `-8B` (`16.82 GiB` BF16) (`arXiv:2610.02665`, Nov 12, 2026):**
   - **License:** **`NVIDIA Nemotron Open Model License`** (commercial use permitted).
   - **Architecture (`NemotronLabsSigmaModel`):** 26-layer (`3B`, `hidden=3072`) or 34-layer (`8B`, `hidden=4096`) backbone operating in a **16-dimensional continuous token-embedding space** with a monotone degree-32 Bernstein noise schedule. The `-distill-spec` checkpoints package **both** a 2-NFE Phased-DMD diffusion drafting head (drafts **32 tokens in 1 parallel call**) and an autoregressive verification head (`~4.24B` total stored parameters for `3B` = `8,084.9 MB` across 2 shards).
   - **Why `3B` works & `8B` fails on 12 GB:** `Sigma-distill-spec-3B` loads natively in `D:\CubicWave\.venv-train-cu128` (`transformers 4.57.6 >= 4.55`, BF16 GPU) using **`~9.1 GiB` VRAM** (`4,096` max tokens) and delivers **exact lossless greedy AR output at `2.61×` speedup on HumanEval (`AL = 7.90`) and MBPP (`AL = 9.21`)**. `Sigma-distill-spec-8B` requires `> 17.5 GiB` BF16 VRAM (OOM on 12 GB). Note `-distill-spec` is a pre-SFT base completion model (use raw `tokenizer(prompt)`, not chat templates), whereas `nvidia/Nemotron-Labs-Sigma-3B-instruct` is chat-tuned pure few-step diffusion.

### 3.3 Dedicated 3D-as-Code & Sub-10B Coders (`Dust`, `GLB-3D-Coder`, `Qwen3.5`, `Inkling-2-Mini`)
1. **`Sandflow/dust-research-v1-{2b, 4b, 9b}` (`arXiv:2612.20963`):**
   - Stock `Qwen3_5ForConditionalGeneration` post-trained on `sand3d` v1.7 Python (`<think>` removed, 1–4 `512×512` reference images or text + compact JSON header `{"task":"generate","lang":"sand3d",...}`).
   - **Crucial Empirical Proof on Nat's Disk (`D:\AI\sandflow-bench\RESULTS_v7.txt`):**
     - `Dust-9B`: `F@2% = 0.666` (`1,438` median tokens)
     - **`Dust-4B`: `F@2% = 0.663` (`1,275` median tokens)** — only `0.003` behind `9B`, beating **Claude Opus 5.5 (`0.625`)**, **Kimi K3.1 Pro (`0.581`)**, and **`CubicWave v7 Qwen4-35B-A3B` (`0.396`)**!
     - **`Dust-2B`: `F@2% = 0.627` (`1,117` median tokens)** — *still beats Claude Opus 5.5!*
   - **License Trap & Strategic Lesson:** All three `Sandflow/dust-research-v1-*` checkpoints are **`CC-BY-NC-4.0`** (non-commercial) and emit slow Blender `bpy` scripts. **Do not use Dust weights or distill from Dust outputs.** Instead, copy Dust's *exact architectural formula* — stock **`Qwen/Qwen3.5-2B` or `4B` (`Apache-2.0`)**, `<think>` stripped, compact JSON control header (`bbox`, `joints`, `domain`), integer-mm named part functions — trained directly on **`@khr3/cad` v0.30.0** (`< 5 ms` Node compile, zero Blender!).
2. **`ccore/Qwen3.5-4B-GLB-3D-Coder` (`Apache-2.0`, Nov 5, 2026):**
   - Fine-tuned from `Qwen/Qwen3.5-4B` on `ccore/ThreeJS-3D-GLB-Assets` (`3,918` tested assets across 40 game domains). Runs today on `D:\AI\llama-b13054-cuda12.4\llama-server.exe` (`Q4_K_M = 2.52 GiB`, `Q8_0 = 4.17 GiB`).
   - **Fatal Flaw for Direct Runtime Use:** Requires unlimited output tokens (`-1`) because responses average **`20,000` tokens (up to `72,000` tokens)** of `<think>` + standalone HTML/Three.js boilerplate (`~4–6 minutes` per asset on RTX 4070 Super) with zero `KHR_implicit_shapes` colliders or `KHR_physics_rigid_bodies` joints. Salvage its `Apache-2.0` prompt taxonomy from `ccore/ThreeJS-3D-GLB-Assets`, not its output format.
3. **`Qwen/Qwen3.5-0.8B`, `Qwen/Qwen3.5-2B`, `Qwen/Qwen3.5-4B` (`Apache-2.0`):**
   - Non-standard **3:1 Hybrid Gated DeltaNet + GQA** (`full_attention_interval = 4`: only **6** full-attention layers in `0.8B`/`2B` = **`12 KiB/tok`** KV cache; only **8** full-attention layers in `4B` = **`32 KiB/tok`** KV cache = `1.0 GiB` at 32K ctx) + native ViT image encoder (for image/turnaround-to-`@khr3/cad`!) + 1-layer MTP head.
   - Runs **immediately** on Nat's `llama-b13054` binary (`unsloth/Qwen3.5-4B-GGUF` `Q4_K_M = 2,614 MB`, `2B` `Q4_K_M = 1,221 MB`, `0.8B` `Q4_K_M = 508 MB`).
   - For local PyTorch LoRA/QLoRA in `D:\CubicWave\.venv-train-cu128`, upgrade `transformers` from `4.57.6` to `>= 5.16.0` (which also resolves PEFT `0.22.0`'s deprecation warning!).
4. **`thinkingmachines/Inkling-2-Mini` (`Apache-2.0`, Nov 20, 2026):**
   - **Looped Multimodal MoE (`inkling2_loop`):** `26.4B` total / `3.4B` active (`5.4B` effective looped active); `24` physical layers where middle layers `6..17` loop **`3` times** (`48` logical layers), `8` of `128` routed experts per token, 1M context, native vision (`mmproj-F16.gguf` `610 MiB`), frontier agentic coding (`SWEBench Verified = 79.2%`, `Vibe Code Bench = 77.9%`).
   - **12 GB VRAM Constraint:** All `26.4B` expert weights must sit in memory. `Q4_K_M` (`15.47 GiB`) OOMs pure 12 GB VRAM. Use it **offline on Nat's 64 GB DDR5 + Ryzen 9800X3D** via `llama.cpp` MoE CPU expert offloading (`-ngl 999 -ot ".ffn_.*_exps.=CPU"`, using only `~4.5 GiB` VRAM at `~28–42 tok/s`!) as a high-IQ **Apache-2.0 synthetic teacher/repair agent**, NOT as the real-time in-game generator (avoid `UD-Q2_K_XL` `8.51 GiB` 2-bit quant for precision CAD coordinates).

---

## 4. The Smol Training Playbook Recipe for `@khr3/cad` Specialists (`135M – 4B`)

Inspecting **`HuggingFaceTB/smol-training-playbook`** (*Ben Allal, Tunstall, Wolf et al.*) alongside Nat's existing **`D:\MangosteenTV\training\train.py`** (`SmolLM2-135M-Instruct` + compiler-gated recipe check + normalized-brief split) and **`D:\CubicWave\AGENTS.md`** (where Stage-3 GRPO failed at `p = 0.87`) yields a concrete, battle-tested training blueprint for `@khr3/cad@0.30.0`:

### 4.1 Data Curation & Leak-Free Splits (80% of Model Gains)
1. **100% Compiler-Verified Targets Before a Single Gradient Step:** Generalize `D:\MangosteenTV\training\train.py`'s `--recipes` gate (`node check-recipes.mjs`): every training target across all 6 domains (cars, pew-pew launchers, boats, planes/helis, junk, foliage) **must** compile in `< 5 ms` via `@khr3/cad` `compileCadDocument`, pass `@khr3/core` `loadKhrGlb`, rest at `z = 0` (`y = 0` glTF), have zero Z-fighting/disconnected parts, and validate `KHR_implicit_shapes` + `KHR_physics_rigid_bodies` joints. Deduplicate conflicting answers for identical briefs.
2. **Group-Split by Normalized Root Brief:** Never random-split revisions/mutations of the same vehicle or launcher across train/val (prevents memorization inflation, exactly as `split_data()` in `D:\MangosteenTV\training\train.py` does).
3. **Kill Explicit `<think>` Bloat in Favor of Structured Headers + Latent Loops:** `Dust-2B/4B` (`1,100–1,275` tokens, `<think>` stripped) crushed `35B` thinking models. Format prompts with a deterministic 1-line JSON control header (populated by User/Workshop or `@tabular-decide`'s Kumo/Decision router):
   ```json
   {"domain":"launcher","units":"mm","bbox":[680,180,260],"colliders":"implicit","joints":["recoil_prismatic","magazine_breakaway"],"tri_budget":1800}
   ```
   Use `/no_think` on `Qwen3.5-0.8B/2B/4B` (or $K=2$ latent loops with `enable_thinking=False` on `Dory2.0-4B`) so 100% of output tokens are executable Kolmogorov recipe code (`250–600` tokens).

### 4.2 Stage 1 — Domain Mid-Training (Continued Pretraining with WSD)
- **Playbook Rule:** When teaching a small base model (`SmolLM2-135M`, `Qwen3.5-0.8B-Base` / `2B-Base` / `4B-Base`) a **new core structural language** (`@khr3/cad` schema, `Kolmo` `src/watercraft/*` / car stencils, salvaged & transpiled `CubicWave` recipes), run **continued pretraining (mid-training)** *before* chat SFT.
- **Mixture & Schedule:** **40% general code/math replay** (prevents Python/YAML/geometry catastrophic forgetting) + **60% `@khr3/cad` & `Kolmo` code/recipes**, using **AdamW (`β1=0.9, β2=0.95, weight_decay=0.1, grad_clip=1.0`)** with **FP32 master weights** and a **Warmup-Stable-Decay (WSD)** schedule (`2–5%` warmup, constant peak LR `2e-5` for `4B` / `5e-5` for `0.8B–2B` / `1e-4` for `135M`, linear decay over the final **10–20%** of tokens). WSD matches cosine while letting you extend token budgets as new salvaged assets land without restarting.

### 4.3 Stage 2 — SFT Hyperparameter Discipline (Why Packing & High BS Hurt Small Datasets)
- **Mask User Prompts (`{% generation %}` / `assistant_only_loss=True`):** Compute cross-entropy loss **only** on the assistant's recipe tokens (improves strict constraint adherence on IFEval/schema bounds).
- **Do NOT Pack Small Curated Datasets (`< 10,000` recipes) & Keep `Effective Batch Size <= 32`:** The Smol Playbook's SFT ablations prove that while sequence packing gives `3–5×` throughput on massive corpora, on smaller curated datasets packing + `effective_batch_size >= 128` starves the model of gradient updates and drops constraint-following accuracy! With `1k–8k` curated `@khr3/cad` recipes, use `packing=False`, `effective_batch_size = 16` or `32` (`micro_batch = 2, grad_accum = 8`), and train for **3 to 5 epochs** (Playbook shows 5 epochs nearly doubles code generation scores vs 1 epoch).
- **SFT Learning Rate:** Sweep `{1e-5, 3e-5}` for full SFT (`135M` / `0.8B`), or `{5e-5, 1e-4}` for Rank-16/32 LoRA (`2B` / `4B`). Remember square-root scaling ($\eta \propto \sqrt{B}$) whenever scaling batch size below $B_{\text{critical}}$.

### 4.4 Stage 3 — Fixing CubicWave's `p = 0.87` GRPO Failure: APO-zero & On-Policy Distillation
In CubicWave v6, Stage-3 GRPO was discarded (`p = 0.87`). The Smol Playbook explains why naive GRPO misfires on `< 20B` models (high rollout variance + length reward hacking) and gives two vastly superior upgrades powered by `@khr3/cad`'s `< 5 ms` Node verifier:
1. **Compiler-Graded `APO-zero` (Anchored Preference Optimization) in `trl.DPOTrainer`:**
   - Sample $N=8$ recipes per brief from the Stage-2 SFT checkpoint, compile & score all 8 in `< 40 ms` total via `@khr3/cad` + `loadKhrGlb` (checking exact bbox error, grounded contact, joint validity, triangle budget, and Kolmogorov token length).
   - Pair clean shortest passing recipes ($y_c$) against near-miss / verbose / colliding rejects ($y_r$).
   - Train **1 epoch** with `loss_type="apo_zero"` (+15–20 pts over SFT in Playbook ablations, beating vanilla DPO), **`LR = 1e-6`–`5e-6` (`~10×` smaller than SFT LR)**, and **`β = 0.1`**.
2. **On-Policy Distillation (`GOLD`) or DAPO-Penalized RLVR:**
   - For `135M` / `0.8B` / `2B` students, **on-policy logit distillation** from a `4B` (`Dory2.0-4B K=4` or `Qwen3.5-4B`) or `Inkling-2-Mini` teacher delivers **`+7–10` benchmark points over GRPO in `1/10th` the GPU hours** (1 student rollout graded in 1 teacher forward pass).
   - If running online GRPO against the `< 5 ms` `@khr3/cad` compiler, **always apply the DAPO overlong completion penalty** ($L_{\max} = 800, L_{\text{cache}} = 200$) so the model cannot reward-hack by emitting bloated procedural code.

---

## 5. Concrete Local Setup Recipes on Nat's Windows 11 Box

### 5.1 Serve `Dory2.0-4B-GGUF` via `shan18/llama.cpp` (`PR #32766`) on RTX 4070 Super
Nat's current `D:\AI\llama-b13054-cuda12.4\llama-server.exe` (`#31764`) predates `dory2` (`#32766`). Build the pinned `nemotron-academia` commit (`c7a2009584dce855eb7dece379010e89f1ceb521`) either natively on Windows 11 with Visual Studio 18 + CUDA 12.8 (`sm_89`) or inside `WSL2 Ubuntu-24.04`:

**Option A — Native Windows 11 PowerShell Build (MSVC + CUDA 12.8, `sm_89`):**
```powershell
git clone --branch nemotron-academia https://github.com/shan18/llama.cpp.git D:\AI\llama.cpp-dory
Set-Location D:\AI\llama.cpp-dory
git checkout --detach c7a2009584dce855eb7dece379010e89f1ceb521

cmake -S . -B build-cuda128 `
  -G "Visual Studio 18 2026" -A x64 `
  -DGGML_CUDA=ON -DGGML_CUDA_GRAPHS=ON `
  -DCMAKE_CUDA_ARCHITECTURES="89" `
  -DLLAMA_BUILD_SERVER=ON -DLLAMA_BUILD_TESTS=OFF -DLLAMA_BUILD_EXAMPLES=OFF
cmake --build build-cuda128 --config Release --target llama-server --parallel 16
```
*(If CMake on this system uses the VS 2022 generator name with VS 18, omit `-G` and run inside `"C:\Program Files\Microsoft Visual Studio\18\Community\VC\Auxiliary\Build\vcvars64.bat"` with `-G Ninja` or default VS discovery; or run the exact Linux CMake recipe inside `wsl -d Ubuntu-24.04` where CUDA `/usr/local/cuda-12.8` passes straight through `/dev/dxg`.)*

**Download `Q8_0` (`4.09 GiB`) or `BF16` (`7.68 GiB`) & Launch with `K=2` + `last_loop` (`5.44 GiB` total VRAM @ 32K ctx):**
```powershell
& "D:\CubicWave\.venv-train-cu128\Scripts\python.exe" -c "from huggingface_hub import hf_hub_download; hf_hub_download('niruai/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF', 'Dory2.0-4B-Q8_0.gguf', local_dir=r'D:\AI\gguf')"

D:\AI\llama.cpp-dory\build-cuda128\bin\Release\llama-server.exe `
  -m D:\AI\gguf\Dory2.0-4B-Q8_0.gguf `
  --alias dory-kolmo --host 127.0.0.1 --port 8081 -ngl 999 `
  --ctx-size 32768 --parallel 1 --batch-size 512 --ubatch-size 512 `
  --cache-type-k f16 --cache-type-v f16 --flash-attn on `
  --no-context-shift --jinja --reasoning off `
  --temp 0.6 --top-p 0.95 --top-k 0 `
  --override-kv "dory2.num_loops=int:2,dory2.recurrent_kv_cache_mode=str:last_loop"
```
*(Change `dory2.num_loops=int:4` for complex multi-joint cars/helicopters; VRAM stays identical at `5.44 GiB` thanks to `last_loop`!)*

### 5.2 Serve `Dory2.0-4B` with Per-Request Dynamic Loops & `loop_draft` Self-Speculation (`WSL2 vLLM`)
When you want **per-request dynamic loop switching** (`K=1` for foliage/junk, `K=2` for boats/props, `K=4` + `loop_draft` self-speculative decoding for articulated vehicles/launchers on the *same* server):
```bash
# Inside: wsl -d Ubuntu-24.04
uv venv ~/.venv-dory-vllm --python 3.12 && source ~/.venv-dory-vllm/bin/activate
VLLM_USE_PRECOMPILED=1 \
VLLM_PRECOMPILED_WHEEL_COMMIT=0b5a44fe08c86883a71223ec2920865ca5c1a227 \
uv pip install "git+https://github.com/fladhak/vllm.git@dory2-rebase-20261103"

vllm serve nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 \
  --dtype bfloat16 \
  --gpu-memory-utilization 0.88 \
  --max-model-len 16384 \
  --hf-overrides '{"n_recurrent_loops": 4, "recurrent_kv_cache_mode": "last_loop"}' \
  --speculative-config '{"method": "loop_draft", "num_speculative_tokens": 3, "draft_loops": 1}' \
  --enable-prefix-caching \
  --reasoning-parser nemotron_v3 \
  --tool-call-parser qwen3_coder --enable-auto-tool-choice
```
Per-request loop control from Node/Python: pass `extra_body={"vllm_xargs": {"num_loops": 2}, "chat_template_kwargs": {"enable_thinking": False}}`.

### 5.3 Zero-Compile Immediate Run Today (`Qwen3.5-4B` / `2B` / `0.8B` & `Bolt-E4B` on Existing `llama-b13054`)
Using Nat's **already-built** `D:\AI\llama-b13054-cuda12.4\llama-server.exe`:
```powershell
# Qwen3.5-4B Q8_0 (~5.8 GiB VRAM @ 32K ctx, Apache-2.0) — ready immediately:
D:\AI\llama-b13054-cuda12.4\llama-server.exe `
  -hf unsloth/Qwen3.5-4B-GGUF:Q8_0 `
  --alias qwen35-kolmo --host 127.0.0.1 --port 8082 -ngl 999 `
  --ctx-size 32768 --flash-attn on --jinja

# Offline 26.4B Looped-MoE Teacher (Inkling-2-Mini Q4_K_M, Apache-2.0) fitting 12 GB VRAM via DDR5 expert offload:
D:\AI\llama-b13054-cuda12.4\llama-server.exe `
  -hf unsloth/Inkling-2-Mini-GGUF:Q4_K_M `
  --alias inkling-teacher --host 127.0.0.1 --port 8083 -ngl 999 `
  -ot ".ffn_.*_exps.=CPU" --threads 16 --ctx-size 16384 --flash-attn on --jinja
```

### 5.4 Local 12 GB LoRA / QLoRA Training Setup (`Qwen3.5-2B/4B` & `SmolLM2-135M` vs `Dory2.0-4B`)
1. **Native Windows (`SmolLM2-135M` / `SmolLM3-3B` / `Qwen3.5-0.8B/2B/4B`):**
   - `SmolLM2-135M-Instruct` (`LlamaConfig`) and `SmolLM3-3B` (`SmolLM3Config`) train **today** in `D:\CubicWave\.venv-train-cu128` (`transformers 4.57.6`).
   - For `Qwen/Qwen3.5-{0.8B,2B,4B}`, create a cloned venv (leaving `D:\CubicWave` untouched!) at `D:\AI\.venv-kolmo-train` with `transformers >= 5.16.0`, `peft >= 0.22.0`, `trl >= 1.19.0`, `bitsandbytes >= 0.50.2`, targeting `["q_proj","k_proj","v_proj","o_proj","in_proj_qkvz","in_proj_ba","out_proj","gate_proj","up_proj","down_proj"]`.
2. **WSL2 Ubuntu-24.04 (`Dory2.0-4B-BF16` 4-Bit QLoRA with Triton GDP Kernels):**
   - Inside `Ubuntu-24.04`, install `torch>=2.10+cu128`, `flash-linear-attention`, `bitsandbytes`, `peft`, `trl`, and `NVIDIA-NeMo/Automodel` (or `transformers` PR `#52466`).
   - Train with `BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4", bnb_4bit_compute_dtype=torch.bfloat16)`, `r=16, lora_alpha=32`, regex `target_modules=r".*\.mixer\.(q|k|v|o|a|b|z|out|up|down)_proj$"`, per-loop gradient checkpointing, `packing=False`, `assistant_only_loss=True`, `lr=5e-5` (WSD 10% decay, 4 epochs), peaking at **`~6.4 GiB` VRAM** on the RTX 4070 Super.
