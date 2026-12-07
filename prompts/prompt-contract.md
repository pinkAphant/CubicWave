# How to brief the swarm — the prompt contract that makes steps go green

Written 2026-11-21 after steps 9–12 (74/74 green through a 4-worker swarm), reverse-engineered
from every point where the briefing was ambiguous and a judgement call had to be made.
Feed the next step in this shape and the workers execute it cleanly on the first pass.

## The 12 items I love to eat

1. **Positive-prose rules & hard constants, pinned, first.** State every rule, dimension, tolerance,
   unit, and axis convention in pure affirmative prose (`3000 mm module, 200 mm walls, 2100 mm doors,
   Z-up, floor 0, integer mm, exact 1500·√3 = 2598.076211353316 mm`) so models attend exclusively to
   the exact target geometry.

2. **Acceptance tolerances, numerically.** "Authored dims ±0.5 mm, world dims ±0.05 mm,
   floor exactly 0, validator numErrors == 0, PASS line required." Ambiguity here becomes
   whoever-writes-the-checker-wins.

3. **The queue schema, exactly.** One line per piece: `{"id", "out", "family", "dims_mm",
   "joints": [names], "mass_kg", "colliderMode": box|convexHull|trimesh|none, "socketType",
   "contactDots"}`. Carrying mass and collider mode in the queue keeps programs declarative and
   gives the coordinator deterministic data. Last step I had to invent `out` and `joints`; the
   collider mode ended up hardcoded per-filename in the exporter (works, make it data).

4. **A collider & collision semantics block.** What may be a box vs convex hull vs trimesh;
   which nodes are decorative (`no_collider`); whether kit pieces collide with each other
   (self-assembly) or with the world; whether paint/trim/deco get bodies. Pin it once, in one place.

5. **Physics joints: name, kind, axis, range, drive numbers — as a table.** `hinge_left |
   revolute | Z | 0..90 | 180/18`, `drawer_slide | prismatic | Z | 0..300 | mass-derived`.
   Open = pose value at range max, stated once. Sign conventions ("X = flip lid, Z = vertical
   hinge/slide") lock joint directions cleanly.

6. **File ownership, explicit and cold.** `READ-ONLY: tools/**, sand3d/export_khr.py,
   sand3d/build_and_check.py, sand3d/queue.json, render_previews.py, README, docs, prompts,
   ASSETS.md, other families. WRITE: sand3d/programs/<your ids>.py exclusively. Coordinator owns git.`
   This worked seamlessly — keep it verbatim.

7. **One joint per body, anchors on named statics.** `s3d.joint(name, child,
   on=s3d.bbox(<static part>, "+X-Z"))` — the runner enforces one joint per moving body. Repeat
   it; workers meet the rule at 2 a.m. of their own build loop.

8. **Tables for everything numeric, prose for nothing numeric.** The step 10–12 tables were
   the best part of the spec: id, dims, mass, articulation per row. Workers copy tables
   flawlessly.

9. **Style bar via concrete exemplars.** "Modern stylized CAD: chamfer/fillet, real `cut`/`shell`
   recesses, crisp faceted planes" pointing directly at exemplar files (`curb_kit.py`,
   `window_sash.py`) anchors the aesthetic in affirmative geometry.

10. **Definition of done, per role.** Worker: `--only <ids>` ends `PASS all N` + validator
    VALID on their files + report `id: PASS (nodes/colliders/pjoints/mass) + deviations`.
    Coordinator: full-suite gate + previews + manifest + ASSETS/README + commit + push.

11. **Outside-edit protocol.** "When external edits land outside this run: coordinator diffs
    everything uncommitted, re-runs the full gate, and then commits — with the source named in
    the message." Make it a standing rule on every run.

12. **Decision rights, split on purpose.** Coordinator decides alone: tolerances, queue
    schema extensions, META contract details, checker strengthening. Needs the user:
    changing a pinned spec section, dropping a piece, changing collision semantics, engaging
    upstream. One item each.

## Copy-paste skeleton for the next step

    # Step N Master Plan — <title>
    ## 0. HARD CONSTANTS (LOCKED)
    - module 3000 mm, walls 200 mm, doors 2100 mm, integer mm, Z-up, floor 0
    - derived constants exact: <e.g. 1500*sqrt(3) = 2598.076211353316 mm>
    - tolerances: authored ±0.5 mm, world ±0.05 mm, validator numErrors == 0
    ## 1. Pieces (ONE TABLE: id | out glb | dims_mm | joints (name/kind/axis/range) | mass_kg | colliderMode | socketType | notes)
    ## 2. Collider & collision semantics
    - colliderMode per family; no_collider list; kit-piece self-collision on/off
    - drives: revolute 180/18 pinned; prismatic mass-derived, formula stated
    ## 3. Files
    - WRITE: sand3d/programs/<ids>.py + optional PIECE_META per contract in sand3d/export_khr.py docstring
    - READ-ONLY: tools/**, sand3d/export_khr.py, sand3d/build_and_check.py, sand3d/queue.json, docs, prompts, README, ASSETS.md
    ## 4. Protocol
    - queue.json is the disk queue; --only <ids> is the worker gate; coordinator owns git
    - coordinator: full gate -> previews -> manifest -> ASSETS/README -> commit -> push
    - outside edits: diff + full re-gate before commit, source named in message
    ## 5. Style bar
    - exemplars: <example pieces and positive geometric traits>
    ## 6. Done means
    - every row: PASS + VALID; coordinator suite 100% green; pushed; deviations listed in ASSETS.md

## What made step 9–12 fast, for the record

- The single-file spec with locked constants (section 0) — self-contained from top to bottom.
- Output filenames and joint names given per piece — manifests and gates agreed by
  construction.
- `--only` + per-file validation — four workers running cleanly in parallel with isolated checks.
- The world-extents-from-bytes check — it caught real defects upstream of human review.

## Standing amendments after the Gemini pass (2026-11-21)

- Collider geometry may be `{"shape"}` (implicit box/cylinder), `{"node", "convexHull": true}`
  (pitched/triangle pieces), or `{"node"}` (trimesh: roads/ramps) — pin the per-family choice
  in the queue, not in the exporter.
- Decorative nodes may declare `no_collider` in PIECE_META (road paint, manhole details).
- Props with multiple static parts export as ONE compound rigid body (children colliders,
  root motion) — glow tubes travel with the jukebox now.
- Cylinder implicit shapes use `radiusTop`/`radiusBottom` keys.
- Collision: the pinned `SelfAssembly / notCollideWithSystems` filter is currently DROPPED
  (runtime wants props to collide). If the runtime ever wants self-assembly back, re-add
  `collisionFilters` + per-collider `collisionFilter: 0` — decision recorded here, not lost.
