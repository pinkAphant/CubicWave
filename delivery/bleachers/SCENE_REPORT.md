# WO-C12-016 — C12 bleachers and stadium stands

## Delivered

- 14 queueable C12 modules in `modules/`: straight bench/seat/aisle bays, accessible deck, support frame, triangle infill, inner/outer 30° wedges and aisle wedges, and straight/side/sector guardrails.
- Exact parameterized recipes in `sand3d/recipes/stands/`: closed 12-sector bend, rectangular grandstand, 90° race-track corner, U-shaped stand, and polygonal football stand.
- Scene builders for the closed bend and rectangular grandstand consume the exact recipes without custom vertex edits.
- Standalone queue fragment: `sand3d/queue_fragments/WO-C12-016.json`.

## Geometry contract

- Straight bay: 3000 × 3000 mm; three 1000 mm radial tiers; tread elevations 450, 900, and 1350 mm.
- Stepped aisle: six 500 mm treads at 225, 450, 675, 900, 1125, and 1350 mm. There are no seat or bench colliders in aisle modules.
- Wedges: exact 30° radial edges at 0°/30° in local space, annulus-center origin, and no √2 bisector translation. Inner R=3000..6000 mm; outer R=6000..9000 mm.
- Accessible bay: clear 3000 × 3000 mm deck at 450 mm with a 1500 × 1500 mm turning marker. An external accessible route is required; this module does not pretend to include a ramp.
- Guardrails are separate modules placed only on declared exposed edges.

## Verified receipts

- `source_audit.json`: 14/14 sources build; dimensions, floors, classification, sockets, and exact recipe audits pass.
- `shipped_geometry_audit.json`: all exported dimensions match; C12 footprint lattice and yaw checks pass.
- `collision_and_rail_audit.json`: shipped aisle colliders and tread elevations pass; closed bend has 24 exposed rails, rectangular grandstand 7, and no internal rails.
- Closed bend: 36/36 symbolic radial seams close with zero exact arithmetic error.
- Assembly smoke tests: closed bend 18109.281 × 18109.281 × 2110 mm; rectangular grandstand 15070 × 3040 × 2450 mm; both grounded.
- `validation.txt`: 14/14 GLBs VALID with zero errors and zero warnings.

## Remaining gates

- Top/perspective renders and close-camera seam/rail renders are not yet produced.
- Live player traversal, runtime collision reload, and resource-disposal tests are not yet run.
- Race-track, U-shaped, and polygonal layouts have exact stock-module recipes but not separate visual/traversal receipts.
- Accessible-route construction and traversal remain integration work.
- Central queue/manifest merge and full-repository gates remain for the integration owner.
