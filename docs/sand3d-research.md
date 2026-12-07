# Sand3D — research receipt (what it is, why the kit is moving to it)

All claims from primary sources fetched 2026-11-21. Untrusted-page discipline: these are
vendor descriptions, quoted as such; the install facts below were verified on this machine.

## What Sand3D is

**sand3d** — Sandflow's open-source (Apache-2.0) Python library for writing 3D objects as
short programs, built for LLMs, running over Blender's `bpy`. Current version 1.7.0
(release notes in the README citation block).

- Every object is a program: profiles, solids, edits, frames, joints, assemblies — one flat
  `s3d.<verb>` surface where every object category is authored directly as a sand3d program.
- Named topology: parts, edges and faces are reached directly by symbolic face and edge anchors.
- Deterministic: the same program builds the same mesh, bit for bit.
- Terse: a part uses 2–6× fewer tokens than Blender Python / CadQuery / FeatureScript;
  the whole API fits in a system prompt (~3,600 tokens).
- Structure-first authoring: the head function is a table of contents (parts list), details
  follow, one function per part — designed so a model commits to a plan before details.
- Units millimetres by default; exports GLB, URDF, USDA, IFC, OBJ, STL in one call
  (`s3d.export(obj, "x.glb")`).
- **Joints are first-class**: `s3d.joint("door_hinge", door, at=..., axis="-Z",
  range=(0, 143))`, `kind="prismatic"` for slides, `kind="continuous"` for spin. GLB export
  writes meshes + materials + "the joints in each node's extras, at the current pose".

Sources:
- https://github.com/Sandflow-ai/sand3d (README, fetched 2026-11-21)
- https://sand3d.sandflow.ai (docs)

## The dataset (why "bot catnip" was the right read)

**Sand3D** the *dataset*: 106,094 3D objects, each written as a short sand3d program —
Objaverse (66,887), CAD from Zero-To-CAD + CADFS (24,495), Articraft articulated
mechanisms (9,209), AutoMate assemblies (3,169), NVIDIA SimReady (2,334). 10,456 objects
are articulated. Every object ships with its program, the OpenUSD the program exports, and
a render; each carries an F-score against its source (floors 0.70 Objaverse/static
SimReady, 0.90 CAD and articulated-with-every-joint-right). CC BY 4.0, Apache 2.0 for the
library.

The bet, in their words: one consistent code substrate so a language model learns 3D
shapes, not tool conventions. Clean by construction — parts separate and named, joints
declared — because each object is produced by running its program.

Source: https://huggingface.co/blog/Sandflow/sand3d-106094-3d-objects-in-one-code-substrate-for
(fetched 2026-11-21)

## Why it fits this kit

The kit's standing rules already are sand3d's rules: every piece a deterministic program,
exact integer millimetres, named parts, placement by lattice. What sand3d adds on top:

- a real boolean/edit vocabulary (`cut`, `hole`, `fillet`, `chamfer`) instead of
  hand-merged boxes;
- native joints with axes and ranges — the door set's motion becomes data, not just
  keyframes;
- five export formats from the same program, URDF included (ROS/PyBullet/MuJoCo-ready).

What it does not replace: the KHR tag + interactivity layer. sand3d's GLB carries joints
in node `extras`; the ratified `KHR_node_hoverability`/`KHR_node_selectability` +
`KHR_interactivity` wiring stays a separate concern (the tools/ set keeps it).

## Install facts, verified on this machine (2026-11-21)

- arm64 macOS, no Homebrew, system python 3.9 — too old (needs 3.11 or 3.13).
- Used the bundled CPython at
  `/Applications/AutoClaw2.app/Contents/Resources/app/vendor/python/bin/python3` (3.13)
  to create `.venv-sand3d/`; `pip install sand3d` pulls `bpy` 5.2.5 as a dependency.
- bpy has no wheel for Python 3.12 and none for Intel Macs from 5.2 on — irrelevant here
  (arm64 + 3.13), but it is why the venv pins to the vendor interpreter.

## sand3d 1.6.3 export units, verified on this machine (2026-11-21)

`s3d.export`'s docstring says the .glb is written "in metres". Empirically (all three
checks 2026-11-21): raw accessor coordinates stay in program mm (a 3000×300×2550 box
exports max coord 2550; declaring `s3d.units("mm")` first changes nothing), and
metres arrive via a **root node scale of 0.001** applied in `urdf.glb_tree` over the
raw tree (`top.matrix_basis = Matrix.Scale(_metres(), 4) @ world[root]`). So the files
are world-correct metres in any conforming viewer — but reading bare accessor coords
calls them mm, which is exactly how this repo briefly mis-diagnosed its own files as
1000× oversized (they were not).

Pre-scaling the scene by hand is the wrong fix: joint pivots are authored mm inside the
library's own mechanism data, so scaling meshes breaks joints (observed: hinge node at
−449.02 with parts at metres), and `s3d.units("m")` refuses after authoring. The right
contract, now in `sand3d/build_and_check.py` (§3): export library-native, then recompute
WORLD-space extents from the shipped bytes — every node's TRS applied to every vertex —
and demand authored mm / 1000 with the floor at Y=0. The manifest records `world_dims_mm`
per piece.

## glb export pose defect, found 2026-11-21 (pre-existing since step 6)

The world-extents check above caught a second, older export bug. In jointed pieces, the
leaf subtree composes with a broken Z-up→Y-up remap: door_hinged_single exports its leaf
swung **2.1 m below the floor** (world Y −2.1…+3.0, extents 5100 mm vs the 3000 mm module)
— identical in the step-7 git commit and after `s3d.pose(obj, 0, joint=…)` (rest pose), so
it is the library's `urdf.glb_tree` frame composition, not the authored pose. Affected:
door_hinged_single, door_hinged_double, gate_arch, window_casement (jointed subtrees) and
facade_shopfront (its `sign` node, a program-authored rotation, lands 340 mm outside the
module). 16/21 pieces are world-exact; these 5 still pass the Khronos validator and the
authored-dims check (historically carried `ok: false`; current `out_sand3d/manifest.json` has `0` entries with `ok: false`).
the tree is rebuilt (upstream fix or a runner-side glb writer) — planned as step 9. The
old check never saw it because it only grepped the joint name out of the JSON.
