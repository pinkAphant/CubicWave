# WO-C12-025 — Glass-shaft KHR physics elevator

## Shipped modules

- `c12_elevator_3x3.glb`: exact 3000 × 3000 × 9000 mm shaft, 1200 mm door opening.
- `c12_elevator_6x6.glb`: exact 6000 × 6000 × 9000 mm shaft, 2400 mm door opening.
- `assembly.json` and `sand3d/recipes/vertical/glassElevator.json` declare the three landing heights, joint targets, controls, and controller binding.

Both GLBs contain 44 nodes, 44 colliders, 15 physics joints, and 756 triangles. `elevator_lift` is a vertical prismatic joint with 0…6 m limits and a real linear force drive. The compact and panoramic lift stiffness values are 102024 and 184428 respectively; damping is 8740.46 and 15800.06. Cab doors are physically connected to `elevator_lift`.

The driven cab floor, separate enclosure lock bodies, guide rails, landing sills/frames, and sliding cab/landing leaves all have collision. The enclosure lock joints use a 1 mm authoring range and are latched at target zero by KHR3, avoiding a single convex hull across the passenger volume. Landing walking surfaces and the cab floor are flush at Y = 0.2, 3.2, and 6.2 m, corresponding to lift coordinates 0, 3, and 6 m.

## Runtime proof

`threejs-khr-world/src/core/elevatorController.ts` sends floor and door targets only through `JointRuntime.applyTarget`. Arrival and interlock decisions use measured `getCoordinate` values. Calls, floor selection, repeated requests, mid-travel direction changes, automatic dwell/close, and unexpected door opening during travel are covered by the focused controller tests beside the module.

The queue registration is the JSON array `sand3d/queue_fragments/WO-C12-025.json`; the coordinator merged both entries into shared `queue.json` after the central gates passed. `build_and_check.py --only c12_elevator_3x3,c12_elevator_6x6` passed 2/2 with exact authored/world dimensions and Khronos VALID. `c12_gate.py --only c12_elevator_3x3,c12_elevator_6x6` passed 2/2, including zero-drift self-tests. Both queue records are now `ok: true`.

## Remaining integration gates

KHR reload/resource-stability checks, shaft/cab/door close-camera renders, and live Rapier player/luggage-cart rides remain for integration. `panoramic_workbench.png` is a reviewed 900 × 900 exterior workbench preview of the 6 m module generated from the same source program as the gated GLB; it is not a ride proof. Physical button clicks still need scene wiring to `call` and `selectFloor`; the controller and named control geometry are present, but existing scene/runtime files were intentionally not changed. The focused controller tests and runtime type check pass; they are not a substitute for the live ride.
