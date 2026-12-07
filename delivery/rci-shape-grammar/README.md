# WO-C12-011 RCI shape grammar receipt

## Delivered source pack

- 14 standalone shape programs and three zone assemblies.
- 42 deterministic expanded recipes: light, medium, and dense for every shape.
- Segmented wall solids, articulated hinged/rollup leaves, real window apertures, uncapped stair openings, and deterministic furniture clearance solving.
- Exact party-wall pitch and industrial vehicle approach rectangles are machine-readable.
- Fourteen medium-plan SVGs and fourteen schematic axonometric SVGs are in `renders/`. They are source diagrams, not shipped-GLB renders.

## Measured medium assemblies

| Program | Dimensions mm (including accessories) | Source triangles | Budget | Mesh nodes |
|---|---:|---:|---:|---:|
| c12_rci_shack_3x6 | 3000.0 x 6000.0 x 3900.0 | 812 | 1100 | 68 |
| c12_rci_cottage_6x6 | 6000.0 x 6600.0 x 4200.0 | 908 | 1200 | 76 |
| c12_rci_loot_house_6x9 | 6000.0 x 9000.0 x 4350.0 | 1100 | 1400 | 92 |
| c12_rci_row_house_3x6 | 3000.0 x 6000.0 x 6650.0 | 1692 | 2200 | 141 |
| c12_rci_apartment_core_12x12 | 12000.0 x 12000.0 x 7325.0 | 3072 | 3900 | 256 |
| c12_rci_shop_6x9 | 6000.0 x 9750.0 x 3700.0 | 1200 | 1500 | 100 |
| c12_rci_diner_9x12 | 9000.0 x 12900.0 x 4325.0 | 1524 | 2000 | 127 |
| c12_rci_office_floor_12x12 | 12000.0 x 12000.0 x 7425.0 | 3168 | 4000 | 264 |
| c12_rci_service_frontage_6x3 | 6000.0 x 3200.0 x 3600.0 | 876 | 1100 | 73 |
| c12_rci_workshop_9x12 | 9000.0 x 12200.0 x 5620.0 | 1880 | 2400 | 127 |
| c12_rci_warehouse_12x18 | 12000.0 x 18180.0 x 5725.0 | 1908 | 2400 | 159 |
| c12_rci_loading_dock_6x3 | 9000.0 x 9000.0 x 5000.0 | 848 | 1100 | 71 |
| c12_rci_utility_pad_6x6 | 6000.0 x 6960.0 x 3550.0 | 2616 | 3300 | 78 |
| c12_rci_silo_service_corner_6x6 | 6000.0 x 6000.0 x 7300.0 | 2092 | 2700 | 75 |
| c12_rci_residential | 30000.0 x 27000.0 x 7325.0 | 9276 | 11600 | 774 |
| c12_rci_commercial | 28500.0 x 25950.0 x 7425.0 | 6768 | 8500 | 564 |
| c12_rci_industrial | 33000.0 x 32070.0 x 7300.0 | 9344 | 11700 | 510 |

## Verification boundary

Source-level plan and real-geometry smoke tests are in `test_rci_shape_grammar.py`. The collision report covers exact door keep-clear zones, pedestrian rectangles, stair apertures, and vehicle routes; it is not a physics traversal.

Focused temporary exports of the medium row house and workshop parsed cleanly, matched all four expected joint names each, and had no numeric node-name suffixes. Details are in `isolated-export-check.json`; the temporary GLBs were removed.

Not run in this worker: shared full build gate, Khronos validation, C12 GLB gate, KHR3 reload, runtime collision/joint sweeps, and shipped-GLB previews. The coordinator must merge `sand3d/queue_fragments/WO-C12-011.json` before running those gates.

## Reproduce the source checks

```bash
PYTHONDONTWRITEBYTECODE=1 .venv-sand3d/bin/python -m unittest \
  delivery/rci-shape-grammar/test_rci_shape_grammar.py -v
```

Coordinator rerun: 15/15 tests passed. The test harness explicitly resolves `tools/sand3d.py`; invoking it without that path can accidentally import the repository's `sand3d/` directory as a namespace package and produce a misleading missing-`at` error.

## Coordinator asset gates and visual review

- `sand3d/build_and_check.py --only <17 RCI ids>`: **17/17 PASS**, with exact authored/world dimensions and **17/17 Khronos VALID**. Receipt: `out_sand3d/receipts/rci_build.txt`.
- `sand3d/c12_gate.py --only <17 RCI ids>`: **17/17 PASS**, including exact ring self-tests. Receipt: `out_sand3d/receipts/rci_c12.txt`.
- `renders/residential_workbench.png`, `renders/commercial_workbench.png`, and `renders/industrial_workbench.png` are reviewed 900 × 900 workbench previews generated from the same source programs as the gated GLBs. The camera framing was widened so no district building is clipped. These are exterior geometry reviews, not shipped-GLB interior or live-runtime traversal proof.
