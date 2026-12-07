# WO-C12-027 — Urban one-offs, sports props, and C12 court kit

## Delivered

- 8 metric urban props: street light, vehicle signal, pedestrian signal, utility cabinet, bike rack, parking meter, bollard, and trash/recycling pair.
- 3 metric sports props: measured basketball hoop, scoreboard, and courtside bench.
- 3 C12 modules: 3 × 3 m court strip, 3 × 9 m court strip, and 3 m fence edge.
- 1 C12-hybrid module: 3 × 3 m hoop mount pad with four typed anchors for the metric hoop.
- Parameterized recipes for a 15 × 27 m full court, 15 × 15 m half court, and dressed street assembly.
- Standalone queue fragment: `sand3d/queue_fragments/WO-C12-027.json`.

## Court and prop contract

- Court slabs are 120 mm high. Paint inlays are 2 mm high and non-colliding.
- Global 50 mm line rectangles are clipped into each tile. Lines centered on tile seams split in thickness, so adjacent pieces touch without coplanar overlap.
- Keys are C12-friendly 6 × 9 m rectangles. Courts are regulation-inspired, not certified official FIBA layouts.
- Every prop is labeled C12, C12-hybrid, or metric in both its queue entry and exported scene metadata. Metric one-offs do not declare C12 sockets.
- Street props use typed ground mounts; the recipe keeps ground-level prop footprints outside the declared vehicle/through-walk clear zone.

## Shipped hoop measurement

From `modules/court_basketball_hoop.glb`:

- Rim center above mount/playing surface: 3050 mm.
- Rim clear inner diameter: 450 mm within float32 export noise.
- Backboard: 1800 × 1050 mm; bottom 2900 mm above the mount surface.
- Collision belongs to seven actual support/board/rim nodes. Net strands and target paint have no collider; there is no aggregate whole-hoop box across the play volume.

## Verified receipts

- `source_audit.json`: 15/15 sources build; dimensions, floors, classifications, socket policy, court recipes, and source hoop measurements pass.
- `shipped_geometry_audit.json`: all exported dimensions match; C12 footprint lattice and yaw checks pass.
- Full-court audit: 33 C12 tile placements, zero coplanar paint overlap. Half-court audit: 21 C12 tile placements, zero overlap.
- `hoop_geometry_audit.json`: shipped mesh measurements and collider ownership pass.
- Assembly smoke tests pass for full court, half court, and the 11-prop street assembly; all are grounded.
- `validation.txt`: 15/15 GLBs VALID with zero errors and zero warnings.

## Remaining gates

- Hoop close-up, court plan, dressed-street, and assembly renders are not yet produced.
- Live player movement beneath the hoop, lane/sidewalk traversal, runtime typed-mount reload, and resource-disposal tests are not yet run.
- Central queue/manifest merge and full-repository gates remain for the integration owner.
