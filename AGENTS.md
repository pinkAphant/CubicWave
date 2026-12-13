# CubicWave — Agent Quickstart (Updated 2026-12-13)

## Ground Truth & Active Compute (Read First)
- **KIMI VIVACE / KIMI CODE IS SPENT & RETIRED (2026-12-13):** Do **NOT** reference, invoke, or route queues to `kimi`, `kimi-hero`, or `tools/run_kimi_vivace_shards.py` (deleted). All batch generation and repair runs **100% locally** on the Windows 11 RTX 4070 Super box.
- **Active Local Model (`$0` API spend):**
  - `llama-server.exe` on `http://127.0.0.1:8080` serving `sand3d-v6-qwen4-sft-only-Q4_K_M.gguf` (`Qwen/Qwen4-35B-A3B`, SFT-only — Stage-3 GRPO was discarded at `p = 0.87`).
  - Studio UI (`tools/sand3d_app.py`): `http://127.0.0.1:3141` (see `docs/SAND3D_LOCAL.md`).
  - Downstream runtime target: `@pinkaphant/kolmo` + `@pinkaphant/ecctrl@beta` + `@khr3/c12` (`Z[1/2, sqrt(3)]` cyclotomic snap, `[1, 1, 1]` SI world scale, Khronos-VALID KHR `.glb`).
- **Procedural 3D (`sand3d/`):** Python programs in `sand3d/programs/<id>.py` registered in `sand3d/queue.json`, compiled to Khronos-VALID `.glb` in `out_sand3d/`.
- **Single-piece build + validation gate (ALWAYS run after each hand-authored piece):**
  - Windows PowerShell (`D:\CubicWave`):
    ```powershell
    .\.venv-sand3d\Scripts\python.exe sand3d\build_and_check.py --only <id>
    ```
  - Linux / macOS:
    ```bash
    .venv-sand3d/bin/python sand3d/build_and_check.py --only <id>
    ```
- **Preview render (optional):**
  ```powershell
  .\.venv-sand3d\Scripts\python.exe sand3d\render_previews.py <id>
  ```
- **V7 Clean-Up, Zero-Z-Fight Rescore & Local Diagnostic Repair (`HANDOFF.md`):**
  ```powershell
  python tools\apply_v7_clean_patch.py
  python tools\rescore_fixed.py --workers 6
  python tools\retry_wishlist.py --server http://127.0.0.1:8080
  python tools\build_v7_rows.py --also renders\wishlist_retry --max-box-error 0.05
  ```

## `sand3d` House Rules (Do Not Violate)
1. `at(z=...)` places the part's **base** at `z`; `at(x=...)` places the **frame origin** `x`.
2. `join()` rebases the frame to the first member's center and drops later members' materials — use `s3d.group()` to keep per-part colors, and after `join()` place using named face anchors like `at(..., anchor="-X-Z")`.
3. Assign materials directly on each primitive part at creation.
4. API gotchas: `s3d.hole()` takes a diameter (not a profile); `cylinder(name, d, h)`; `wedge()` already rises along `+Z` (no `rx` rotation needed); after `ry=90` a `rect(w, h)` loft section maps `w` vertically, so swap `(w, h)`.
5. Floor at `z = 0`, exact integer millimetres, scale-free nodes, clean names, stay under `tri_budget`. **Strict v7 zero-Z-fight & `BVHTree` connectivity:** stop vertical legs cleanly underneath horizontal beams (never overlap at the same plane), step proud/recessed trims by `>= 4 mm` (or carve pockets with `s3d.cut`), offset stacked deck slabs by `>= 10 mm`, and keep every part physically connected.
6. Copy an existing small program in `sand3d/programs/` and its matching entry in `sand3d/queue.json` as your template rather than inventing fields.

## Execution Discipline
- Work **one piece at a time**: register in `sand3d/queue.json` → write `sand3d/programs/<id>.py` → run `build_and_check.py --only <id>` → verify green before starting the next piece.
- Never claim a piece passed without running `build_and_check.py --only <id>` and seeing it exit `0`.
- Leave a short status note in your final message listing which `<id>`s passed and which (if any) remain so the next agent can resume immediately.
