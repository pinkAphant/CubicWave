# sand3d category map

A read-only survey of `sand3d/` taken on 2026-12-11, so the next agent can find things without opening all of it. Nothing in `sand3d/` was changed.

## 1. State of the folder

| Item | Count | Note |
|---|---|---|
| Entries in `sand3d/queue.json` | 490 | All ids unique; every id has a matching program in `sand3d/programs/`. |
| Families in the queue | 56 | Grouped into 8 categories below. |
| Programs in `sand3d/programs/` | 569 | 490 are queue pieces; 79 are shared kits, scenes and review scripts with no queue entry. |
| Queue entries with `ok: false` | 15 | Listed in section 4. |
| Queue entries with no `ok` field | 88 | Never marked either way. |
| Queue entries whose `.glb` is not on disk | 484 of 490 | `out_sand3d/` holds 7 `.glb` files and `out_sand3d_hf/` holds 100 under other names. `out_sand3d_mashup/` is empty. Most `.glb` files in the project (2,759) are in `renders/wishlist_run/glb/`. |
| Work-order fragments in `sand3d/queue_fragments/` | 11 | `WO-C12-011` to `WO-C12-027`, with gaps. |

The missing `.glb` files are the main mess. The programs and queue entries are intact, so the pieces can be rebuilt with `build_and_check.py --only <id>`; whether the 100 files in `out_sand3d_hf/` cover some of the 484 was not checked.

## 2. Queue families by category

| Category | Families (pieces) | Total |
|---|---|---|
| C12 buildings and structures | `c12_architecture` (52), `c12_struct` (12), `c12_tower_structure` (14), `c12_tower_interior` (7), `dreamcast_tower` (9), `c12_hotel_shell` (11), `c12_hotel_guest` (5), `c12_roof_urban` (9), `c12_igloo` (6), `c12_timber` (6), `c12_treefort` (6), `c12_court` (4), `c12_gadgets` (7), `c12_elevator` (2), `c12_escalator` (3) | 153 |
| C12 roads, bridges and landscape | `c12_cobblestone_roads` (23), `roads` (12), `c12_hill_roads` (5), `c12_bridge` (12), `c12_bridge_creek` (2), `c12_bridge_river` (1), `c12_drawbridge` (3), `c12_toll` (3), `c12_beach_stairs` (7), `c12_forest` (5) | 73 |
| C12 venues and obstacles | `c12_skatepark` (19), `c12_bleachers` (14), `c12_derby` (11), `c12_obstacles` (6), `c12_launchers` (3), `sports_props` (3) | 56 |
| Space station and hangar | `station_rooms` (24), `station_props` (24), `station_structure` (10), `station_equipment` (6), `station_conduits` (5), `station_cargo` (5), `station_doors` (3), `sf_hangar` (9) | 86 |
| Themed packs | `vice_pack` (22), `shinobi_edo` (8), `fae` (5), `fae_prop` (1) | 36 |
| RCI set | `rci_residential` (5), `rci_industrial` (5), `rci_commercial` (4), `rci_scene` (3) | 17 |
| Generic streets, houses and docks | `house_props` (18), `industrial_street` (13), `marine_docks` (12), `urban_props` (8), `residential_skins` (8), `metric_prop` (3) | 62 |
| Vehicles and engines | `vehicle` (3), `tld_engine` (4) | 7 |

Total: 490. The new monster truck families (`mt_track`, `mt_smash`, `mt_hat`, `mt_jumbo`, `mt_rally`) would form a ninth category; none is registered yet. See [mt_work_order.md](<docs/mt_work_order.md>).

## 3. The 79 programs without a queue entry

They fall into four kinds, judged by filename only:

- **Shared kits and helpers** (suffix `_common`, `_kit`, or `_*_common`): imported by several pieces, e.g. `c12_bleacher_kit`, `c12_bridge_common`. Not pieces; do not register.
- **Scene assemblies** (`c12_scene_*`, `*_scene_*`, `build_*_scene.py`, `c12_ring_town`, `c12_rci_scenes`): compose pieces into a level.
- **Review and audit scripts** (`*_review_scene*`, `*_audit`, `court_audit`): produce checks or review renders.
- ** Builders and exporters** (`c12_rci_builder`, `c12_rci_delivery`, `c12_rci_render`, `_vehicle_shell`): support code.

The full list is: every `.py` in `sand3d/programs/` whose name is not an id in `queue.json`.

## 4. Pieces marked `ok: false` (15)

Not listed individually here. To get them:

```bash
python3 -c "import json;print([e['id'] for e in json.load(open('sand3d/queue.json')) if e.get('ok') is False])"
```

## 5. Other folders in `sand3d/`

| Path | Holds |
|---|---|
| `queue_fragments/` | 11 work-order fragments, `WO-C12-011` to `WO-C12-027` |
| `recipes/` | 17 entries: per-theme folders (igloo, urban, roofs, marine, hotel, bridge, …) and the scripts `validate_c12_020_024.py`, `audit_c12_020_024.py` |
| `fixtures/urban/` | 2 fixture `.glb` files |

## 6. Suggested tidy-up, in order

1. Rebuild the 484 pieces that have no `.glb` on disk, or mark them in the queue as not built. Check first whether `out_sand3d_hf/` already covers some of them.
2. Set `ok` on the 88 entries that have none, by running `build_and_check.py --only <id>` on each.
3. Fix or drop the 15 entries with `ok: false`.
4. Move the 79 non-piece programs into `sand3d/programs/_lib/` and `sand3d/programs/_scenes/`, or list them in a `sand3d/README.md`, so they stop looking like pieces.
5. Decide whether `queue_fragments/` is still live; if not, archive it.
