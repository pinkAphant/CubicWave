# WORK ORDER — Monster Truck Slice, Wave 1 (Arena)

Read AGENTS.md first (it has all commands and rules). Do NOT scan the whole repo.

Mission: Build 3 arena pieces for the monster truck game in sand3d, ONE piece at a time, each passing `.venv-sand3d/bin/python sand3d/build_and_check.py --only <id>`. Style: PS2 / Dreamcast-era low-poly, flat clear colors, chunky readable shapes.

1. `mt_track_stadium_wall_fence` — 6000 × 500 × 3000 mm concrete stadium wall segment with a red-and-white catch fence on top and sponsor-colored band along the base (tri_budget: 800). Must be one connected island.
2. `mt_track_car_crush_wedge` — 3000 × 3000 × 1000 mm steel grate wedge ramp for crushing parked cars, rising from z=0 at one edge to 1000 mm at the other, with yellow side rails (tri_budget: 800). One connected island; `wedge()` already rises along +Z.
3. `mt_smash_porta_potty` — 1200 × 1200 × 2300 mm blue plastic porta-potty booth with lighter blue door, white roof cap and vent stack (tri_budget: 800). Separate islands are wanted here (door, roof, body) so they can fly apart as debris.

Sizes are starting estimates. If the true bounding box differs (for example the fence raises the wall height), update `dims_mm` in the queue to the real bbox.

Workflow (strict):
- Inspect ONE small existing file in `sand3d/programs/` and its matching entry in `sand3d/queue.json` as your template. Good picks: `sand3d/programs/sf_hangar_gantry.py` or `sand3d/programs/c12_bleacher_bench_3x3.py`.
- For each piece: add to `sand3d/queue.json` (family `mt_track` for pieces 1–2, `mt_smash` for piece 3, `joints: []`, `out: "<id>.glb"`), write `sand3d/programs/<id>.py`, run `.venv-sand3d/bin/python sand3d/build_and_check.py --only <id>`, and confirm exit 0 before starting the next piece.
- If you run low on turns/credits, stop cleanly after the current piece and report which IDs passed and which remain.

Rules that are easy to get wrong:
- No size limit on a piece. Triangle counts: about 800 for a simple prop or car, up to about 8,000 for a complex piece. Stay under `tri_budget`.
- Floor at z=0, integer millimetres, one material per primitive at creation, `s3d.group()` instead of `join()` where colors must survive.
- No coplanar faces: vertical legs stop underneath beams, stacked slabs are offset by at least 10 mm.

When finished, report: which IDs passed, the true bbox of each, and any new API gotchas.

Next waves (97 pieces) are listed with ids, sizes and budgets in [mt_work_order.md](<docs/mt_work_order.md>): Wave 2 is the rest of the track tiles (`mt_track_*`), Wave 3 the smashables (`mt_smash_*`), then truck hats (`mt_hat_*`), jumbotron props (`mt_jumbo_*`) and rally clutter (`mt_rally_*`).
