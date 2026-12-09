# CubicWave — Agent Quickstart (Low-Token Contract)

## Ground Truth
- **Procedural 3D (`sand3d/`):** Python programs in `sand3d/programs/<id>.py` registered in `sand3d/queue.json`, compiled to Khronos-VALID `.glb` in `out_sand3d/`.
- **Single-piece build + validation gate (ALWAYS run after each piece):**
  ```bash
  .venv-sand3d/bin/python sand3d/build_and_check.py --only <id>
  ```
- **Preview render (optional):**
  ```bash
  .venv-sand3d/bin/python sand3d/render_previews.py <id>
  ```

## `sand3d` House Rules (Do Not Violate)
1. `at(z=...)` places the part's **base** at `z`; `at(x=...)` places the **frame origin** `x`.
2. `join()` rebases the frame to the first member's center and drops later members' materials — use `s3d.group()` to keep per-part colors, and after `join()` place using named face anchors like `at(..., anchor="-X-Z")`.
3. Assign materials directly on each primitive part at creation.
4. API gotchas: `s3d.hole()` takes a diameter (not a profile); `cylinder(name, d, h)`; `wedge()` already rises along `+Z` (no `rx` rotation needed); after `ry=90` a `rect(w, h)` loft section maps `w` vertically, so swap `(w, h)`.
5. Floor at `z = 0`, exact integer millimetres, scale-free nodes, clean names, stay under `tri_budget`. Avoid coplanar z-fighting: stop vertical legs cleanly underneath horizontal beams (never overlap at the same plane) and offset stacked deck slabs by at least 10 mm.
6. Copy an existing small program in `sand3d/programs/` and its matching entry in `sand3d/queue.json` as your template rather than inventing fields.

## Execution Discipline
- Work **one piece at a time**: register in `sand3d/queue.json` → write `sand3d/programs/<id>.py` → run `build_and_check.py --only <id>` → verify green before starting the next piece.
- Never claim a piece passed without running `build_and_check.py --only <id>` and seeing it exit `0`.
- Leave a short status note in your final message listing which `<id>`s passed and which (if any) remain so the next agent can resume immediately.
