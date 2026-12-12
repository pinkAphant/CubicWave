# Work Order — Monster Truck Vertical Slice (sand3d)

Status: not started. No piece in this order has been built or validated yet.
Scope: the 100-item wishlist for the **Monster Truck Crush Yard + Cursed 1997 Bowling Jumbotron** slice, in five batches.

## 1. What was checked before writing this order

- `sand3d/queue.json` holds 490 entries; none of the 100 items below is registered yet.
- Closest existing pieces: `derby_start_ramp_3x6` (family `c12_derby`) and the `c12_bleachers` family (14 pieces). Reuse those instead of building new ones where noted.
- Queue dimensions are in millimetres (`dims_mm`: `3000` = 3 m). The wishlist uses metres, so every size below is converted to mm.
- All sizes below are **starting estimates**, not measured references. Adjust after the first build of each batch and keep the queue entry in sync.

## 2. Rules for every piece

1. Register in `sand3d/queue.json` → write `sand3d/programs/<id>.py` → run `.venv-sand3d/bin/python sand3d/build_and_check.py --only <id>`.
2. A piece counts as done only when that command exits `0`. Record the result in the status table (section 8).
3. One piece at a time. Fix or drop a failing piece before starting the next.
4. Floor at `z = 0`, integer millimetres, one material per primitive at creation, use `s3d.group()` instead of `join()` where colours must survive.
5. No coplanar faces: legs stop under beams, stacked slabs are offset by at least 10 mm.
6. Island rule by batch:
   - **Single island required** (connectivity check, `islands == 1`): Batch 2 (track) and Batch 3 (hats). These are rigid shapes.
   - **Multi-island allowed and wanted**: Batch 1 (smashables), Batch 4 (jumbotron), Batch 5 (rally clutter). Separate islands become the debris chunks.
7. Triangle counts target the PS2 / Dreamcast era: about **800 tris** for a simple prop or a car, up to about **8,000 tris** for a complex utility piece. The budgets in the tables are ceilings; stay under them.
8. There is no size limit on a single piece. Large structures (tire archway, barn, gas canopy, floodlight tower) are built whole, not split into tiles.

Queue entry template (copy an existing entry; do not invent fields):

```json
{
  "id": "mt_smash_porta_potty",
  "family": "mt_smash",
  "out": "mt_smash_porta_potty.glb",
  "dims_mm": [1200, 1200, 2300],
  "joints": [],
  "tri_budget": 800
}
```

## 3. Build order

| Phase | Batch | Family | Pieces | Why this order |
|---|---|---|---|---|
| 1 | 2 — Track tiles | `mt_track` | 20 | The arena needs a floor, ramps and walls before anything can be crushed or judged. |
| 2 | 1 — Smashables | `mt_smash` | 25 | Core gameplay content; placed on the phase 1 arena. |
| 3 | 3 — Truck hats | `mt_hat` | 20 | Player-facing variety; depends on the `MountSocket_Hat` dimensions of the chassis. |
| 4 | 4 — Jumbotron props | `mt_jumbo` | 20 | Self-contained 320×240 scene; can run in parallel with phases 2–3 if a second agent is available. |
| 5 | 5 — Rally clutter | `mt_rally` | 15 | Outside the stadium; last. |

Suggested first piece to confirm the template: `mt_smash_porta_potty` (small, single build, quick to validate). Suggested first track piece: `mt_track_stadium_wall_fence`.

## 4. Batch 2 — Arena ramps and track tiles (`mt_track`, single island)

Sizes are X × Y × Z in mm.

| # | id | dims_mm | Tri ceiling | Note |
|---|---|---|---|---|
| 26 | `mt_track_container_backflip_wall` | 6058 × 2438 × 6058 | 4000 | Vertical container |
| 27 | `mt_track_container_kicker_double` | 6000 × 6000 × 5200 | 4000 | Two stacked containers |
| 28 | `mt_track_truss_crossover_ramp` | 6000 × 6000 × 2000 | 4000 | |
| 29 | `mt_track_dirt_tabletop_timber` | 6000 × 6000 × 1500 | 4000 | |
| 30 | `mt_track_quarter_pipe_berm` | 6000 × 6000 × 3000 | 4000 | 3 m tile; rotate for corners |
| 31 | `mt_track_car_crush_wedge` | 3000 × 3000 × 1000 | 1500 | Steel grate |
| 32 | `mt_track_stadium_wall_fence` | 6000 × 500 × 3000 | 1500 | |
| 33 | `mt_track_tire_archway_tunnel` | 8000 × 4000 × 6000 | 4000 | |
| 34 | `mt_track_start_light_gantry` | 6000 × 1000 × 3500 | 1500 | |
| 35 | `mt_track_finish_line_arch` | 6000 × 1000 × 5000 | 4000 | |
| 36 | `mt_track_mud_pit_log_border` | 6000 × 6000 × 600 | 1500 | |
| 37 | `mt_track_seesaw_balance_bridge` | 6000 × 3000 × 1200 | 4000 | Static; hinge is a game-side joint |
| 38 | `mt_track_log_crawl_frame` | 6000 × 3000 × 1500 | 4000 | |
| 39 | `mt_track_culvert_pyramid` | 6000 × 3000 × 2000 | 4000 | |
| 40 | `mt_track_flame_projector_pod` | 1200 × 1200 × 1000 | 1500 | |
| 41 | `mt_track_jumbotron_rig` | 4000 × 4000 × 4000 | 4000 | Supports Batch 4 scene |
| 42 | `mt_track_floodlight_tower` | 3000 × 3000 × 15000 | 4000 | Tallest piece in the order |
| 43 | `mt_track_staging_pad_bollards` | 6000 × 6000 × 300 | 1500 | |
| 44 | `mt_track_inflatable_arch_gate` | 8000 × 3000 × 6000 | 4000 | |
| 45 | `mt_track_judge_podium_desk` | 6000 × 1000 × 1200 | 1500 | |

Do not rebuild: a four-row bleacher rack (wishlist item 21) overlaps with the existing `c12_bleachers` family. Check whether it can be placed from those pieces before scheduling it.

## 5. Batch 1 — Smashable county-fair targets (`mt_smash`, multi-island OK)

| # | id | dims_mm | Tri ceiling |
|---|---|---|---|
| 1 | `mt_smash_camper_trailer_rv` | 6500 × 2300 × 2800 | 3000 |
| 2 | `mt_smash_flatnose_school_bus` | 9000 × 2400 × 3000 | 8000 |
| 3 | `mt_smash_porta_potty` | 1200 × 1200 × 2300 | 800 |
| 4 | `mt_smash_speedboat_on_trailer` | 7000 × 2400 × 2200 | 3000 |
| 5 | `mt_smash_above_ground_pool` | 4800 × 4800 × 1200 | 3000 |
| 6 | `mt_smash_ticket_kiosk` | 2400 × 2400 × 2600 | 800 |
| 7 | `mt_smash_hot_dog_cart` | 2000 × 1200 × 2200 | 800 |
| 8 | `mt_smash_tin_tool_shed` | 2400 × 1800 × 2100 | 800 |
| 9 | `mt_smash_pallet_stack` | 1200 × 1000 × 1200 | 800 |
| 10 | `mt_smash_oil_drum_pyramid` | 1800 × 600 × 2650 | 800 |
| 11 | `mt_smash_jersey_barrier` | 2000 × 600 × 1000 | 800 |
| 12 | `mt_smash_lattice_billboard_frame` | 6000 × 300 × 6000 | 800 |
| 13 | `mt_smash_dunk_tank` | 2400 × 2000 × 3500 | 3000 |
| 14 | `mt_smash_popcorn_cart` | 1500 × 900 × 2000 | 800 |
| 15 | `mt_smash_phone_booth` | 1000 × 1000 × 2500 | 800 |
| 16 | `mt_smash_giant_burger_statue` | 2500 × 2500 × 3500 | 3000 |
| 17 | `mt_smash_motel_neon_arrow` | 4000 × 300 × 6000 | 800 |
| 18 | `mt_smash_light_tower_trailer` | 3500 × 1800 × 7000 | 3000 |
| 19 | `mt_smash_green_dumpster` | 1800 × 1200 × 1400 | 800 |
| 20 | `mt_smash_tractor_tire_stack` | 1600 × 1600 × 1600 | 800 |
| 21 | `mt_smash_bleacher_rack` | — | — | Check reuse of `c12_bleachers` first |
| 22 | `mt_smash_flamingo_flock` | 2000 × 1500 × 1200 | 800 |
| 23 | `mt_smash_propane_cage` | 1800 × 1200 × 1800 | 800 |
| 24 | `mt_smash_cardboard_box_fort` | 2400 × 2000 × 2000 | 800 |

## 6. Batch 3 — Monster truck hats (`mt_hat`, single island)

All shells mount on `MountSocket_Hat` on the grey tube-frame chassis. Shell envelope is a placeholder of **4800 × 2400 × 1600 mm** until the chassis socket dimensions are read from the truck model; confirm them before building item 46 and apply the result to the whole batch. Tri ceiling for every hat: **8000** (complex utility-level pieces).

| # | id | # | id |
|---|---|---|---|
| 46 | `mt_hat_1950_panel_van` | 56 | `mt_hat_ufo_saucer_dome` |
| 47 | `mt_hat_goblin_head_cowl` | 57 | `mt_hat_dump_truck_tilted_bed` |
| 48 | `mt_hat_great_white_shark` | 58 | `mt_hat_1930s_hot_rod_coupe` |
| 49 | `mt_hat_bull_skull_horned` | 59 | `mt_hat_cyberpunk_wedge` |
| 50 | `mt_hat_triceratops_armored` | 60 | `mt_hat_pirate_galleon_hull` |
| 51 | `mt_hat_1959_cadillac_tailfin` | 61 | `mt_hat_giant_shopping_cart` |
| 52 | `mt_hat_ice_cream_van_roof_cone` | 62 | `mt_hat_vintage_fire_engine_bell` |
| 53 | `mt_hat_iron_knight_helmet` | 63 | `mt_hat_excavator_cab` |
| 54 | `mt_hat_woodgrain_station_wagon` | 64 | `mt_hat_giant_toilet_bowl` |
| 55 | `mt_hat_giant_high_top_sneaker` | 65 | `mt_hat_dragon_scaled_winged` |

## 7. Batches 4 and 5

**Batch 4 — Jumbotron props (`mt_jumbo`, multi-island OK).** Items 66–85. Metallic 0.95, roughness 0.05. Tri ceiling: **800** each. Size each prop for the 320×240 scene: roughly 800–2000 mm on the longest side. These sizes are scene-relative, so confirm against `mt_track_jumbotron_rig` once it exists.

**Batch 5 — Rural rally clutter (`mt_rally`, multi-island OK).** Items 86–100.

| # | id | dims_mm | Tri ceiling |
|---|---|---|---|
| 86 | `mt_rally_covered_creek_bridge` | 6000 × 6000 × 4000 | 8000 |
| 87 | `mt_rally_grain_silo` | 6000 × 6000 × 18000 | 3000 |
| 88 | `mt_rally_timber_barn_hayloft` | 12000 × 10000 × 9000 | 8000 |
| 89 | `mt_rally_quarry_conveyor_hopper` | 8000 × 4000 × 8000 | 8000 |
| 90 | `mt_rally_saguaro_cactus_cluster` | 3000 × 3000 × 4000 | 800 |
| 91 | `mt_rally_bayou_dock_pier` | 3000 × 9000 × 800 | 800 |
| 92 | `mt_rally_lumber_log_pile` | 6000 × 3000 × 2500 | 800 |
| 93 | `mt_rally_minecart_trestle_arch` | 6000 × 4000 × 4000 | 3000 |
| 94 | `mt_rally_windmill_water_pump` | 4000 × 4000 × 12000 | 3000 |
| 95 | `mt_rally_hay_bale_round` | 1600 × 1600 × 1600 | 800 |
| 96 | `mt_rally_sawhorse_barricade` | 2000 × 1200 × 1000 | 800 |
| 97 | `mt_rally_chevron_turn_sign_row` | 6000 × 300 × 2000 | 800 |
| 98 | `mt_rally_gas_station_canopy` | 12000 × 8000 × 5000 | 8000 |
| 99 | `mt_rally_electromagnet_crane` | 6000 × 6000 × 12000 | 8000 |
| 100 | `mt_rally_roadside_dinosaur_statue` | 8000 × 3000 × 6000 | 3000 |

## 8. Status

| Batch | Registered | Built | Passed `build_and_check` | Open |
|---|---|---|---|---|
| 2 — `mt_track` | 0 / 20 | 0 | 0 | 20 |
| 1 — `mt_smash` | 0 / 25 | 0 | 0 | 25 (item 21 pending reuse check) |
| 3 — `mt_hat` | 0 / 20 | 0 | 0 | 20 (socket size to confirm) |
| 4 — `mt_jumbo` | 0 / 20 | 0 | 0 | 20 |
| 5 — `mt_rally` | 0 / 15 | 0 | 0 | 15 |

Update this table after each piece. The next agent resumes at the first row that is not at its full count.

## 9. Open questions for the owner

1. What are the `MountSocket_Hat` dimensions and the truck shell envelope?
2. Should debris chunks carry any marker in the `.glb` now, or is the rigid-body tagging done later from the `.py` parts?
3. Is the four-row bleacher rack (item 21) covered by the existing `c12_bleachers` pieces?
