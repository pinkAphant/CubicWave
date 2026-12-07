# WO-C12-026 — Exact 3 m × 9 m C12 escalator

## Exact geometry

The full GLB envelope is exactly 3000 × 9000 mm in plan, with a 3000 mm floor-to-floor rise and a 4340 mm overall height including handrails. The central walking incline is 6000 mm long at exactly 30°. Its horizontal projection is `3000√3 = 5196.152422706632` mm. Each landing is exactly `(9000−3000√3)/2 = 1901.923788646368` mm long.

The continuous conveyor arc length is `2 × landing + 6000 = 9803.847577292736` mm. Lower and upper walking/comb surfaces are Y = 0.22 and 3.22 m in the standalone asset; applying the recipe's −0.22 m support-origin offset normalizes them to 0 and 3 m for the controller and host floors.

`c12_escalator_3x9.glb` contains 45 nodes, 21 static trimesh colliders, 24 collider-free step visuals, and 540 triangles. The landing variant is 3000 × 1901.924 × 1340 mm; the central balustrade variant is 3000 × 5196.152 × 4340 mm. Glass balustrades and handrails guard both sides without crossing the entry or exit lanes.

## Runtime proof

`threejs-khr-world/src/core/escalatorController.ts` uses the same exact path derivation as the generator. Rider arc distance is clamped at the two combs, while the 24 presentation-only treads wrap independently. Update substeps are bounded, support height is invariant under reversal, and rider velocity follows the horizontal landings or true 30° incline. Tread poses account for the full tread footprint so they do not sink through landing or ramp surfaces.

The queue registration is the JSON array `sand3d/queue_fragments/WO-C12-026.json`; the coordinator merged all three entries into shared `queue.json` after the central gates passed. The assembly recipe is also recorded in `sand3d/recipes/vertical/escalator3x9.json`. The focused `build_and_check.py` gate passed 3/3 with exact authored/world dimensions and Khronos VALID. The focused `c12_gate.py` gate passed 3/3, including zero-drift self-tests. All three queue records are now `ok: true`.

## Remaining integration gates

KHR reload/resource checks, cutaway/close-step renders, and live Ecctrl/Rapier player rides remain for integration. `side_workbench.png` is a reviewed 900 × 900 side preview generated from the same source program as the gated GLB; it is not a ride proof. The host scene still needs to bind named tread nodes, direction buttons, and supported-player adapters to this controller; existing runtime files were intentionally not changed. The focused controller tests and runtime type check pass; they are not a substitute for the live ride.
