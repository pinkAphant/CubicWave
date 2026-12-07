# Drift Report — 2026-12-03

Target directory: `/Users/nate/Documents/GitHub/CubicWave/docs`

## bot-heaven.md

- **Piece count stale**: Doc claims "246 pieces green before this session; +4 `fae` pieces". Actual on-disk state: `sand3d/queue.json` has 405 entries, `out_sand3d/manifest.json` has 415 pieces (all `ok: true`), `sand3d/programs/` has 480 `.py` files, and `out_sand3d/` has 447 `.glb` files.
- **Unmanifested GLBs**: Law 1 states `out_sand3d/manifest.json` is source of truth, and Law 6 requires registration via `sand3d/queue.json`. Actual state: 32 `.glb` files in `out_sand3d/` are absent from `manifest.json` (including `veh_coupe_group_b.glb`, `veh_crown_vic_98.glb`, `veh_pickup_4x4.glb`, `c12_scene_city.glb`, `fae_cap.glb`, `fae_door.glb`, `fae_stalk_crown.glb`, `fae_window.glb`, `sf_*`), and `veh_coupe_group_b`, `veh_crown_vic_98`, `veh_pickup_4x4` are in `sand3d/queue.json` (uncommitted) but not yet in `out_sand3d/manifest.json`.
- **Naming mismatch (`fae` vs `c12_fae`)**: Doc still refers to the 4 pieces as `fae` pieces; `sand3d/programs/` renamed them to `c12_fae_cap.py`, `c12_fae_door.py`, `c12_fae_stalk_crown.py`, `c12_fae_window.py` (plus `c12_fae_collar.py`), while legacy `fae_*.glb` files remain uncleaned in `out_sand3d/`.

## morgan-mushroom-house.md

- **Status header stale**: Header still says `Status: concept + visuals. Not yet a build step.` even though §1 ("Built reality") and `sand3d/programs/c12_fae_*.py` + `sand3d/programs/fae_scene.py` are already built.
- **File paths stale**: Doc references `sand3d/programs/fae_*.py`; actual programs on disk are `c12_fae_cap.py`, `c12_fae_collar.py`, `c12_fae_door.py`, `c12_fae_stalk_crown.py`, `c12_fae_window.py`, `fae_prop_snail_mailbox.py`, and `fae_scene.py`.
- **Missing companion props (8 of 9)**: Of the 9 listed companion pieces (toadstool stepping stones, snail mailbox, acorn lantern, fireflies, twig fence, clay chimney pipe, mushroom stools, woven rush doormat, mini garden shed), only `fae_prop_snail_mailbox.py` exists as a standalone program; the other 8 are absent as standalone programs in `sand3d/programs/`.

## fae-work-orders.md

- **WO-FAE-005 (Door Click-Clack Demo) unbuilt**: Still open; no viewer page or three.js click-to-open/close demo for `fae_scene.glb` exists in `tools/` or `sand3d/`.
- **Legacy GLBs left behind after WO-FAE-003 rename**: WO-FAE-003 receipt states `fae_stalk_crown/fae_cap/fae_door/fae_window` were renamed to `c12_fae_*`, but the old `fae_cap.glb`, `fae_door.glb`, `fae_stalk_crown.glb`, and `fae_window.glb` still exist in `out_sand3d/` outside `manifest.json`.

## sand3d-research.md

- **Pinned version stale**: Doc records `sand3d` 1.6.3 and `bpy` 5.2; `docs/fae-work-orders.md` (WO-FAE-000) records the rebuilt `.venv-sand3d` as `sand3d` 1.7.0 and `bpy` 5.2.5.
- **Broken-pose `ok: false` count stale**: Doc claims 5 pieces (`door_hinged_single`, `door_hinged_double`, `gate_arch`, `window_casement`, `facade_shopfront`) carry `ok: false` in `out_sand3d/manifest.json` pending step 9; current `out_sand3d/manifest.json` has `0` entries with `ok: false`.

## c12-kimi-work-orders.md

- **WO-C12-007 (Runtime integration) & WO-C12-009 (People, vehicles, street life) incomplete**:
  - Vehicles: `veh_coupe_group_b.py`, `veh_pickup_4x4.py`, `veh_crown_vic_98.py`, `_vehicle_shell.py`, `export_ecctrl_crown_vic.py`, and `tools/verify_khr_vehicles.mjs` are uncommitted on disk and missing from `out_sand3d/manifest.json`. `veh_crown_vic_98.py` + `export_ecctrl_crown_vic.py` still export a static 59-body prop (`mass: 0`, `wheels: 0`) rather than a drivable hinged KHR rig.
  - Runtime/consumer integration: `out_sand3d/` assets (including furniture, interiors, and vehicles) are not yet uploaded to R2 `kolmo-assets` or wired into `threejs-khr-world` / `threejs-khr-house`.

## c12-urban-assembly-contract.md

- **Unlinked implementation**: Doc specifies the assembly contract and proof gate without linking directly to `sand3d/c12_assembly_gate.py` or `sand3d/c12_gate.py`.

## c12-urban-expansion-work-orders.md

- **Queue vs. manifest filename drift**: `sand3d/queue.json` (405 entries) and `out_sand3d/manifest.json` (415 entries) use divergent naming schemes for road/sidewalk/light pieces (e.g., `road_straight_6x6` in `queue.json` vs `R_Straight_6x6.glb` in `manifest.json`) and 155 manifest entries do not match `queue.json` IDs 1:1.
- **Unlinked deliverables**: Implemented work orders (`c12_igloo_*`, `dock_*`, `c12_stone_stair_*`, `c12_bleacher_*`, `c12_bridge_*`, `c12_drawbridge_*`, `c12_tower_*`, `c12_hotel_*`, `c12_elevator_*`, `c12_escalator_*`, `court_*`, `delivery/neighborhood-mcp`) are not back-linked with completion receipts in this doc.

## khr-moving-parts.md

- **No drift detected** in spec research itself, except the doc does not link to the actual repo writers (`sand3d/export_khr.py`, `tools/build_doors.py`, `tools/verify_khr_vehicles.mjs`) that implement the KHR extensions.
