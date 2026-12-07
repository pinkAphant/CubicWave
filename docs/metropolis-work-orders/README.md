# CubicWave Metropolis Work Orders — Master Index & Batch Spec

**Compiled Master Queue:** [`master_queue.jsonl`](master_queue.jsonl)  
**Companion Hardware & LoRA Roster:** [`../windows-4070s-master-work-roster.md`](../windows-4070s-master-work-roster.md)  
**Verified Total:** **1,147** unique, buildable `sand3d` 1.7.0 work-order items (`804,118` bytes · `sha256: df933f9a2ffc079e`)

This directory holds the full metropolis expansion corpus for CubicWave's procedural `sand3d` 1.7.0 pipeline and KHR3 automatic room/block furnishing algorithm. Every item is sized in exact integer millimetres (`+Z` up, floor seated at `z = 0`, minimum feature thickness `>= 10 mm` to clear the anti-wafer gate), uses only valid `sand3d` 1.7.0 material presets, and enforces **NO FAKE DOORS** (every door, drawer, gate, lid, cabinet, cooler, vault, blind, and operable window declares real `s3d.joint` mechanisms unless explicitly designed as an open-aperture / open-front / doorless shell).

---

## 1. Verified Master Counts

### Headline Totals

| Metric | Verified Value |
|---|---:|
| **Total unique work-order items** | **1,147** |
| **Existing `sand3d/queue.json` IDs checked (0 overlaps)** | **411** |
| **Existing `sand3d/programs/*.py` stems checked (0 overlaps)** | **486** |
| **Tier: `7b-auto`** (lines `1–854` in `master_queue.jsonl`) | **854** (`74.5%`) |
| **Tier: `hero-gemini`** (lines `855–1147` in `master_queue.jsonl`) | **293** (`25.5%`) |
| **Articulated items (`len(joints) > 0`)** | **376** (`32.8%`) |
| **Total declared `s3d.joint` mechanisms** | **600** |
| **Placement class: `c12`** | **241** (`21.0%`) |
| **Placement class: `c12-hybrid`** | **12** (`1.0%`) |
| **Placement class: `metric`** | **894** (`77.9%`) |
| **Dimension bounds (`min` / `max` across `dims_mm`)** | `14 mm` / `18,000 mm` |
| **Triangle budget bounds (`min` / `max` `tri_budget`)** | `100` / `5,600` tris |
| **Distinct `category` buckets** | **24** |
| **Distinct `mount_surface` values** | **13** |
| **Distinct `room_roles` tags** | **64** |

### Breakdown by Catalog

| # | Catalog Files | Total | `7b-auto` | `hero-gemini` | `c12` / `c12-hybrid` / `metric` | Articulated Items (`joints`) | Scope |
|---|---|---:|---:|---:|---|---:|---|
| 01 | [`01-c12-architecture-and-roads.md`](01-c12-architecture-and-roads.md) / [`.jsonl`](01-c12-architecture-and-roads.jsonl) | **204** | 126 | 78 | 183 / 3 / 18 | 48 (`61`) | Rambler + split-level basement, garage, stairs (incl. 3 m C12 triangle spiral), porches/windows, cobblestone roads, skatepark |
| 02 | [`02-monuments-street-and-wildlife.md`](02-monuments-street-and-wildlife.md) / [`.jsonl`](02-monuments-street-and-wildlife.jsonl) | **205** | 145 | 60 | 42 / 9 / 154 | 44 (`68`) | Town-square monuments & spoofs, marble/bronze statues, chainlink fences, ISO shipping containers, smashables, trash/camp, wildlife |
| 03 | [`03-residential-furniture-and-sets.md`](03-residential-furniture-and-sets.md) / [`.jsonl`](03-residential-furniture-and-sets.jsonl) | **250** | 194 | 56 | 1 / 0 / 249 | 112 (`228`) | Living room, bedroom + separate pillows/sheets/duvets, bathroom sets, modular kitchen/dining (w/ dish cavity dims), operable blinds & plants |
| 04 | [`04-clutter-plushies-and-instruments.md`](04-clutter-plushies-and-instruments.md) / [`.jsonl`](04-clutter-plushies-and-instruments.jsonl) | **250** | 214 | 36 | 0 / 0 / 250 | 60 (`67`) | Countertop & cabinet-insert kitchenware, retro gaming/VR/office clutter, bears/marshmallow squishies/holiday decor, full band instruments |
| 05 | [`05-commercial-and-industrial-fillers.md`](05-commercial-and-industrial-fillers.md) / [`.jsonl`](05-commercial-and-industrial-fillers.jsonl) | **238** | 175 | 63 | 15 / 0 / 223 | 112 (`176`) | Bodega/supermarket, diner/cafe/bar, laundromat/salon/arcade/clinic/bank/office, auto garage & spare car parts, industrial warehouse |
| — | **Master Total (`master_queue.jsonl`)** | **1,147** | **854** | **293** | **241 / 12 / 894** | **376 (`600`)** | Priority-sorted: all `7b-auto` (`1–854`) then `hero-gemini` (`855–1147`), ordered by catalog `01→05`, `category`, `id` |

### Breakdown by Category (All 24 Categories)

| Catalog | `category` | Items | `7b-auto` | `hero-gemini` | Articulated | Total Joints | Avg `tri_budget` |
|---|---|---:|---:|---:|---:|---:|---:|
| 01 | `c12_architecture` | 52 | 37 | 15 | 20 | 24 | 980 |
| 01 | `c12_stairs` | 36 | 21 | 15 | 4 | 4 | 1,608 |
| 01 | `c12_porches_windows` | 44 | 28 | 16 | 24 | 33 | 1,280 |
| 01 | `c12_cobblestone_roads` | 38 | 26 | 12 | 0 | 0 | 1,083 |
| 01 | `c12_skatepark` | 34 | 14 | 20 | 0 | 0 | 1,566 |
| 02 | `monuments` | 38 | 26 | 12 | 11 | 14 | 1,986 |
| 02 | `statues` | 34 | 7 | 27 | 1 | 1 | 1,803 |
| 02 | `fences_containers_smashables` | 56 | 48 | 8 | 15 | 28 | 1,018 |
| 02 | `trash_rural_camp` | 44 | 44 | 0 | 17 | 25 | 594 |
| 02 | `wildlife` | 33 | 20 | 13 | 0 | 0 | 449 |
| 03 | `living_room` | 58 | 47 | 11 | 16 | 31 | 890 |
| 03 | `bedroom_and_bedding` | 52 | 41 | 11 | 23 | 54 | 810 |
| 03 | `bathroom` | 44 | 33 | 11 | 19 | 40 | 827 |
| 03 | `kitchen_and_dining` | 53 | 38 | 15 | 36 | 78 | 947 |
| 03 | `blinds_and_plants` | 43 | 35 | 8 | 18 | 25 | 862 |
| 04 | `kitchenware_clutter` | 64 | 60 | 4 | 17 | 20 | 374 |
| 04 | `tech_gaming_office` | 68 | 61 | 7 | 20 | 22 | 390 |
| 04 | `plushies_decor_holiday` | 60 | 46 | 14 | 7 | 8 | 546 |
| 04 | `musical_instruments` | 58 | 47 | 11 | 16 | 17 | 685 |
| 05 | `retail_bodega` | 48 | 38 | 10 | 20 | 31 | 1,210 |
| 05 | `food_diner_bar` | 50 | 35 | 15 | 21 | 32 | 1,210 |
| 05 | `civic_services_office` | 56 | 37 | 19 | 41 | 68 | 1,410 |
| 05 | `auto_garage` | 48 | 38 | 10 | 14 | 22 | 1,113 |
| 05 | `industrial_warehouse` | 36 | 27 | 9 | 16 | 23 | 1,476 |
| — | **Total** | **1,147** | **854** | **293** | **376** | **600** | — |

---

## 2. JSONL Record & Furnishing-Algorithm Schema

Every line in `master_queue.jsonl` (and `01-*`..`05-*.jsonl`) is a standalone JSON object with **exact 10 keys**:

```json
{
  "id": "kitchen_base_cab_600_door",
  "category": "kitchen_and_dining",
  "placement_class": "metric",
  "room_roles": ["kitchen"],
  "mount_surface": "floor",
  "dims_mm": [600, 600, 900],
  "joints": ["cab_door_hinge"],
  "tri_budget": 680,
  "tier": "7b-auto",
  "prompt": "..."
}
```

| Field | Type | Contract |
|---|---|---|
| `id` | `string` | Globally unique `snake_case` slug (`^[a-z][a-z0-9_]*$`), collision-free against all 411 `sand3d/queue.json` entries and all 486 `sand3d/programs/*.py` stems. |
| `category` | `string` | One of the 24 catalog categories listed in Section 1. |
| `placement_class` | `string` | `"c12"` (exact 3000 mm / 6000 mm / 3 m equilateral-triangle C12 modular snap), `"c12-hybrid"` (real-world footprint aligned to C12 pads/curbs, e.g. ISO shipping containers & road arches), or `"metric"` (free-placement SI millimetre furniture/prop/clutter). |
| `room_roles` | `string[]` | Non-empty list of semantic room/zone tags consumed by the KHR3 automatic room/block furnisher to filter candidate assets for a room or exterior lot. |
| `mount_surface` | `string` | Support surface contract (see table below) determining which parent collider/socket surface receives the prop's `z = 0` base or `+Y` back mounting plane. |
| `dims_mm` | `[int, int, int]` | Target outer bounding box `[width_x, depth_y, height_z]` in integer millimetres (passed to `kolmogorov_mini3d.py --dims w,d,h`). |
| `joints` | `string[]` | Exact `s3d.joint` names required on export (passed to `kolmogorov_mini3d.py --joints j1,j2`). Empty `[]` ONLY for genuinely static or explicitly open-aperture/doorless pieces. |
| `tri_budget` | `int` | Target low-to-medium poly CAD triangle ceiling (`100–5,600`). |
| `tier` | `string` | `"7b-auto"` (clean primitive/CSG/boolean pieces targeted for unattended local 7B generation in `<= 4` attempts) or `"hero-gemini"` (complex organic silhouettes, multi-joint cabinetry/instruments, or curved skate/architectural landmarks). |
| `prompt` | `string` | Self-contained `sand3d` 1.7.0 geometry + coordinate + joint + material brief using strictly valid presets. |

### `mount_surface` Placement Contract (13 Surfaces)

| `mount_surface` | Count | Furnishing Algorithm Placement Rule |
|---|---:|---|
| `floor` | 703 | Seats `z = 0` flush on interior floor slab, terrain pad, or foundation deck. |
| `countertop` | 81 | Seats `z = 0` on kitchen/diner/bodega/bathroom counter plane (`z ≈ 860–920 mm`). |
| `wall` | 75 | Aligns rear `+Y` mounting plane flush against room/exterior wall face at category clearance height. |
| `shelf` | 59 | Seats `z = 0` inside open bookshelf / gondola / rack bay (`dims_mm[2]` checked against parent clear shelf height). |
| `table` | 55 | Seats `z = 0` on dining, coffee, end, or picnic tabletop surface. |
| `road` | 53 | Snaps onto C12 road grid (`3×6 m` / `6×6 m` / `30°/60°/90°` cobble segments, crosswalks, curbs, drains, street props). |
| `desk` | 39 | Seats `z = 0` on office/bedroom/studio desktop surface (`z ≈ 740–760 mm`). |
| `bed` | 29 | Layers onto bare bed mattress top (`pillow`, `bolster`, `fitted_sheet`, `duvet`, `throw_blanket`, plushies). |
| `window` | 22 | Mounts in/over C12 window aperture or casing header (Venetian/vertical/roller blinds, curtains, shutters, awnings). |
| `roof` | 13 | Snaps onto C12 roof eaves/ridge sockets (`z = 3000/6000 mm` dormers, chimneys, skylights, rooftop vents). |
| `ceiling` | 9 | Suspends from interior ceiling plane (`z = 2700–3000 mm`: fans, hatches, hanging planters, range hoods, shop lights). |
| `cabinet_interior` | 5 | Drops directly into upper/lower kitchen cabinet clear shelf cavities (`plate + bowl + mug` pre-arranged dish inserts). |
| `air` | 4 | Elevated airborne wildlife waypoints (flying crow, seagull, soaring birds). |

### `room_roles` Taxonomy (64 Tags)

- **Residential Interiors:** `living` (310), `bedroom` (276), `kitchen` (146), `dining` (109), `office` (100), `studio` (93), `hallway` (87), `bathroom` (71), `basement` (63), `study` (45), `entry` (32), `utility_room` (19), `utility` (17), `nursery` (12), `attic` (11), `closet` (6), `laundry` (6), `mudroom` (5), `ceiling` (1).
- **Commercial, Hospitality & Civic Interiors:** `bodega` (58), `diner` (55), `supermarket` (40), `bar` (32), `restaurant_kitchen` (26), `cafe` (25), `clinic` (24), `lobby` (22), `arcade` (19), `deli` (17), `pharmacy` (17), `bank` (13), `laundromat` (11), `salon` (10), `video_rental` (8), `post_office` (7), `breakroom` (6), `barbershop` (5), `conference` (3), `server_room` (3).
- **Industrial, Auto & Logistics:** `garage` (84), `workshop` (58), `warehouse` (57), `industrial` (49), `loading_dock` (22), `harbor` (16), `stockroom` (12).
- **Exterior, Urban, Civic Plaza & Nature:** `park` (160), `exterior` (143), `street` (128), `town_square` (101), `rural` (95), `alley` (88), `plaza` (80), `yard` (66), `lot` (58), `porch` (53), `camp` (47), `skatepark` (34), `backyard` (22), `roof` (16), `highway` (13), `forest` (12), `pond` (12), `rooftop` (7).

### Approved `sand3d` 1.7.0 Material Presets (32)

All 1,147 prompts exclusively reference the 32 sanctioned `sand3d.materials.PRESETS` names (zero occurrences of invalid `stone`, `brick`, or `wood`):

`aluminium`, `bark`, `birch`, `brass`, `brushed_steel`, `ceramic`, `chrome`, `concrete`, `copper`, `fabric`, `foam`, `glass`, `glossy_plastic`, `grass`, `leaf`, `leather`, `light`, `marble`, `moss`, `oak`, `painted_metal`, `pine`, `plastic`, `rock`, `rubber`, `sand`, `snow`, `soil`, `steel`, `velvet`, `walnut`, `water`.

---

## 3. Exact 4-Retry Batch Runner Spec (`cubicwave-sand3d-7b-v4`)

The master queue is pre-sorted so **Wave 1 (`7b-auto`, lines `1–854`)** executes first in catalog order (`01 → 05`), followed by **Wave 2 (`hero-gemini`, lines `855–1147`)**.

### Per-Item Generation Command (Verified Against `tools/kolmogorov_mini3d.py`)

```bash
.venv-mini3d/bin/python tools/kolmogorov_mini3d.py generate \
  --api-base "http://${WIN_IP}:11434/v1" \
  --model cubicwave-sand3d \
  --sft-system \
  --shots 0 \
  --retries 3 \
  --temp 0.2 \
  --rep-penalty 1.0 \
  --out-dir out_sand3d_hf \
  --id "<id>" \
  --dims "<w>,<d>,<h>" \
  [--joints "<j1>,<j2>"] \
  --prompt "<prompt>"
```

### Retry, Gate, & Hero-Escalation Contract

1. **Max 4 attempts per piece (`--retries 3`):** `cmd_generate` runs `total_attempts = 1 + args.retries = 4` attempts (`temp` ramps `0.20 → 0.24 → 0.28 → 0.32`), feeding exact semantic, Blender compile, AABB/connected-solid, anti-wafer, dims tolerance (`--dims-tol-mm 2.0`), joint-export, and Khronos `gltf-validator` errors back into each repair turn.
2. **Zero fake-green artifacts:** `run_compile_check` deletes any failing `.glb` whenever `ok == False`; only Khronos-VALID + physically connected pieces leave `out_sand3d_hf/<id>.glb` on disk alongside `out_sand3d_hf/receipts/<id>.json`.
3. **Resumable auto-skip & escalation:**
   - Before invoking `generate`, the batch driver skips any `id` that already has a non-empty `out_sand3d_hf/<id>.glb` OR is already recorded in `out_sand3d_hf/failed_for_hero_queue.jsonl`.
   - If all 4 attempts fail (non-zero exit or missing `.glb`), the driver reads `out_sand3d_hf/receipts/<id>.json` and appends one JSONL failure record to **`out_sand3d_hf/failed_for_hero_queue.jsonl`**:
     ```json
     {
       "id": "...",
       "category": "...",
       "tier": "7b-auto",
       "dims_mm": [600, 600, 900],
       "joints": ["cab_door_hinge"],
       "tri_budget": 680,
       "prompt": "...",
       "attempts": 4,
       "stage": "compile_check",
       "problems": ["..."],
       "receipt_path": "out_sand3d_hf/receipts/<id>.json",
       "elapsed_sec": 52.4,
       "logged_at": "2026-12-06T00:00:00+00:00"
     }
     ```
4. **Full copy-paste batch driver & Windows 11 RTX 4070 Super setup:** See [`../windows-4070s-master-work-roster.md`](../windows-4070s-master-work-roster.md) (Sections 3.2–3.4) for exact Ollama `Modelfile` registration, LAN verification, and the ready-to-run Python batch loop (`ONLY_TIER="7b-auto"` or `ONLY_TIER="all"`).

---

## 4. Verification Receipt

| Gate | Result |
|---|---|
| JSONL syntax & exact 10-key schema + valid types | **PASS** — `1,147 / 1,147` lines valid |
| Global deduplication (within files, cross-file, vs `411` `sand3d/queue.json`, vs `486` `sand3d/programs/*.py`) | **PASS** — `0` duplicates |
| Valid `sand3d` 1.7.0 material presets (`0` invalid `stone`/`brick`/`wood` directives) | **PASS** — `0` violations |
| NO FAKE DOORS audit (articulated joints vs explicit open-aperture/doorless design) | **PASS** — `376` articulated items (`600` joints), `0` fake doors |
| Volume & zero hand-wavy filler (`>= 1,000` unique actionable items, zero `etc.`/`various`/placeholders) | **PASS** — `1,147` unique items, `0` filler hits |
| Companion [`docs/windows-4070s-master-work-roster.md`](../windows-4070s-master-work-roster.md) path, CLI flag, & dataset audit | **PASS** — all repo paths, CLI flags/subcommands, `LoRAs/round1` (`40`) & `LoRAs/round2` (`430`) counts, and 43-prompt JSON verified against live repo files |
