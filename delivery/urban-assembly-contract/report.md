# WO-C12-010 Urban Assembly Contract

## Delivery

The production scene, matching recipe, GLB, validation receipts, and five rendered previews are complete.

| Item | Path |
| --- | --- |
| Production GLB | `delivery/urban-assembly-contract/c12_urban_contract_scene.glb` |
| Scene generator | `sand3d/programs/c12_urban_contract_scene.py` |
| Assembly recipe | `sand3d/recipes/urban/c12_urban_contract_scene.json` |
| Final receipt | `out_sand3d/receipts/c12_urban_contract_scene.txt` |
| Assembly receipt | `out_sand3d/receipts/c12_urban_contract_scene_assembly.json` |
| Export receipt | `out_sand3d/receipts/c12_urban_contract_scene_export.json` |
| Khronos receipt | `out_sand3d/receipts/c12_urban_contract_scene_khronos.txt` |

GLB SHA-256: `2856ce05472780f71ce07e12c28712f7ef2d85f0ee58f33da89b6c7efac6afba`

## Scene composition

The recipe contains 17 instances in five regions:

- Three square-region instances, including the only door.
- Six triangle instances.
- Two native 3 m x 9 m rectangle instances.
- Four vertical-core instances.
- Two dock instances connected by the `shore_to_water` SO(3) boundary.

The vertical core has four visible columns. The lower walking surface is at 200 mm, the upper platform begins at 2,800 mm, and 14 distinct 200 mm risers reach the 3,000 mm upper walking surface.

The door reuses the articulated 900 x 2,100 mm `door_hinged_single.py` assembly. The GLB rest pose is closed at 0 degrees. Recipe apertures and joint metadata were checked.

## Assembly verification

The production recipe passed 1/1:

```sh
python3 sand3d/c12_assembly_gate.py sand3d/recipes/urban/c12_urban_contract_scene.json --json | tee out_sand3d/receipts/c12_urban_contract_scene_assembly.json
```

| Check | Result |
| --- | ---: |
| Verdict | PASS |
| Instances | 17 |
| Rooms | 2 |
| SO(3) boundaries | 1 |
| Errors | 0 |
| Error codes | 0 |

This is a recipe/interface gate, not a mesh-boolean test or a character-traversal test.

## Measured GLB export

The final export was rerun with the preview-only door pose explicitly unset:

```sh
env -u C12_URBAN_DOOR_PREVIEW_ANGLE PYTHONDONTWRITEBYTECODE=1 .venv-sand3d/bin/python sand3d/programs/c12_urban_contract_scene.py --export
```

| Measurement | Result |
| --- | ---: |
| File size | 764,648 bytes |
| Nodes | 46 |
| Meshes | 46 |
| Colliders | 46 |
| Triangles | 7,020 |
| Physics joints | 1 |
| Animations | 2 |
| `leaf_hinge` nodes | 1 |
| Leaf mass | 81.81 kg |
| Finite transforms | Yes |
| Numeric `.NNN` node names | 0 |
| Non-unit node scales | 0 |
| Export errors | 0 |

The single hinge has a +Y angular axis with limits from 0 to `1.5707963267948966` radians.

Measured bounds in metres:

```text
min:  [-19.5, -1.4901161138336505e-09, -9.0]
max:  [19.5, 3.2, 19.237827990585327]
size: [39.0, 3.200000001490116, 28.237827990585327]
```

## Khronos glTF validation

The validator received an isolated directory containing only the production GLB:

```sh
tmp="delivery/urban-assembly-contract/.khronos-input"
trap 'rm -rf "$tmp"' EXIT
mkdir -p "$tmp"
ln -sfn "$PWD/delivery/urban-assembly-contract/c12_urban_contract_scene.glb" "$tmp/c12_urban_contract_scene.glb"
GLTF_DIR="$tmp" REPORT_OUT=out_sand3d/receipts/c12_urban_contract_scene_khronos.txt bash tools/validate_external.sh
```

Validator `2.0.0-dev.3.10` returned **VALID** for one file:

| Severity or status | Count |
| --- | ---: |
| Errors | 0 |
| Warnings | 0 |
| Information | 50 |
| Hints | 0 |
| Tool failures | 0 |

The 50 informational messages comprise four unsupported-extension notices and 46 unused `TEXCOORD_0` notices.

## Previews

Generated with:

```sh
.venv-sand3d/bin/python sand3d/programs/c12_urban_contract_scene.py --previews
```

All previews are 900 x 900 and were visually inspected:

- `perspective.png`: overall scene and five regions.
- `top.png`: plan arrangement.
- `door_detail.png`: door and open aperture.
- `vertical_detail.png`: four columns and distinct stair treads.
- `dock_detail.png`: dock root and outer contact.

`door_detail.png` uses a static, preview-only 70 degree authoring pose to reveal the opening. It is not a sweep simulation, and it does not alter the exported GLB rest pose of 0 degrees.

## Limitations

No character-clearance or runtime-traversal claim is made.

```text
Live character traversal: NOT RUN
Door sweep simulation: NOT RUN
```
