# C12 Urban Expansion — Stacked Work Orders

**Queue date:** 2026-11-30
**Scope:** CubicWave assets first, with explicit KHR3 runtime orders where geometry alone cannot prove behavior.
**Planning mode:** repository inspection only. No build, test, render, server, or asset generator was run while stacking these orders.

## 1. Read-only repository verdict (Historical 2026-11-30 receipt)

CubicWave is modular enough for parallel asset workers to build in, provided each worker claims a narrow order and leaves receipts. *(Note: historical Kimi runner/board files were retired and deleted on 2026-12-13; see `AGENTS.md` and `HANDOFF.md` for the active 100%-local RTX 4070 Super workflow.)*

What is already real:

- `sand3d/programs/` contains the procedural asset sources and `sand3d/queue.json` registers them.
- `sand3d/build_and_check.py --only ...` provides an isolated build/dimensions/collider/joint/Khronos gate.
- `sand3d/c12_gate.py --only ...` checks exact socket declarations, lattice footprints, C12 yaw steps, and the six-triangle closure self-test.
- `sand3d/export_khr.py` emits colliders, rigid bodies, revolute/prismatic joints, limits, drives, and viewer interactivity.
- `khr3/src/joints.ts` creates Rapier revolute and prismatic joints with limits and configurable motor targets. A real elevator is therefore a runtime mechanics order, not a request to fake motion with a GLB animation.
- `khr3-c12` already supplies exact poses, square/triangle placement, overlap rules, building footprints, and settlement generation.
- The previous worker's handoff reports 269/269 build checks and 247/247 C12 checks passing. Those numbers are handoff evidence, not independently re-run by this planning pass.

Important limits:

- The current per-piece C12 badge does not prove a complete building, connected circulation, moving machinery, arbitrary assembly orientation, or neighborhood correctness. WO-C12-010 adds that missing assembly gate before the large scenes rely on it.
- `README.md` contains historical piece counts from different stages. Use fresh receipts, not an old count in prose, as current status.
- The worktree already contains unrelated modified and untracked files. Workers must stage exact paths only. Never use `git add -A`, `git reset --hard`, or `git clean` to make a claim look tidy.

## 2. Relationship to the existing boards

- `docs/fae-work-orders.md` is complete except its separately parked WO-FAE-005 viewer item. Do not reopen finished fae orders here.
- Historical WO-C12-001..009 board (`docs/c12-kimi-work-orders.md`) was retired and removed on 2026-12-13. These later orders retain their original WO numbers for git history continuity.
- WO-C12-017..019 specialize the bridge portion of WO-C12-003. The existing road-first order retains ordinary roads, road centerlines, and generic road-to-lot behavior.
- WO-C12-011 expands WO-C12-004 into concrete, furnished shape families; it does not ask two workers to build the same generic RCI kit.
- WO-C12-012 expands WO-C12-006 with named skin packs and compatibility receipts; the base material pipeline remains owned by WO-C12-006.
- One worker claims one order at a time, writes `CLAIMED BY / STARTED / FILES EXPECTED` in its own handoff, and does not rewrite another order's receipt.

## 3. Art and construction direction

The target is Rust's understandable construction, The Long Drive's enterable loot buildings and roadside oddness, and a 2027 RuneScape read: N64/PS2-era geometry with crisp 4K-emulator presentation, deliberate silhouettes, honest interiors, and strong materials. The Kolmogorov LoRAs support concept and material studies; they do not replace exact geometry, UV, socket, or physics gates.

**NO FAKE DOORS.** A visible personnel door, car door, roof hatch, toll-booth door, hotel room door, elevator door, or cabinet door needs a real aperture and an articulated leaf where the design implies operation. Decorative background towers must be labeled as background assets and must not be presented as enterable buildings.

## 4. Placement classes and exactness

Use the honest class for each piece:

- **C12:** all public snap interfaces and placement poses use exact `(a + b√3) / 2^k` values and yaw `0..11`. Square, triangular, and rectangular modules such as 3 m × 9 m are welcome. A rectangle does not need to be chopped into fake triangles.
- **C12-hybrid:** a C12 landward/root interface joins an assembly whose outer pieces use SO(3). Docks are the canonical example. Record the exact root pose and the free outer transform separately.
- **Metric prop:** a one-off object has metric dimensions and optional typed mount points but makes no C12 claim.
- **Composed assembly:** a large bridge, skyscraper, hotel, or stadium is an exact recipe of bounded modules, not one giant GLB with a token C12 socket.

Vertical dimensions use integer millimetres or exact formulas. C12 constrains plan snapping and yaw; it does not magically make arbitrary dome curvature, circular seating, or every terrain slope cyclotomic. Use faceted profiles and explicit 30° wedge recipes where exact closure is required.

## 5. Shared definition of done

Every order produces only its claimed files plus receipts. Unless an order says otherwise:

1. Add sources under `sand3d/programs/` and register every standalone piece in `sand3d/queue.json` with dimensions and a justified `tri_budget`.
2. Run `.venv-sand3d/bin/python sand3d/build_and_check.py --only <new ids>` and require PASS plus Khronos VALID.
3. For C12 pieces, run `.venv-sand3d/bin/python sand3d/c12_gate.py --only <new ids>` and require PASS. For C12-hybrid pieces, gate only the declared C12 root and record the SO(3) boundary.
4. Render perspective, orthographic, wireframe, socket-overlay, and close-camera functional-detail previews from shipped GLBs where the existing preview tooling supports them.
5. Prove aperture clearance, floor continuity, headroom, guardrails, collider ownership, and door/joint sweep clearance in the assembly, not only in isolated pieces.
6. Reload through KHR3 for articulated or runtime-integrated assets. Verify named bodies, colliders, joint axes, limits, drives, mass properties, finite transforms, and stable resource counts after repeated loads.
7. Record commands, actual counts, failures fixed, and output paths under `out_sand3d/receipts/` and the order's delivery directory. Never copy the previous worker's claimed totals into a new receipt.
8. Keep generated skins seamless, point-sampled, `REPEAT` wrapped, and at the kit's declared texel density. Record LoRA, prompt, seed, source image, tile size, and material assignments.
9. Stage only the order's files. Do not commit or push unless the owner asks for that handoff.

---

## WO-C12-010 — Urban assembly contract and proof gate

**Depends on:** existing WO-C12-001 contract; do not rewrite its per-piece gate.
**Files:** create `sand3d/c12_assembly_gate.py`, `docs/c12-urban-assembly-contract.md`, and `sand3d/programs/c12_urban_contract_scene.py`; add focused fixtures under `sand3d/fixtures/urban/`.

**Build:** a scene-recipe gate that consumes exact piece IDs, poses, socket names, placement class, floor/storey datum, circulation links, and functional joint names. Support `c12`, `c12-hybrid`, and `metric` without blurring them. Test square/triangle closure, 3 m × 9 m rectangular snapping, vertical stacking, stair/elevator landing alignment, mixed C12/SO(3) roots, duplicate/overlap rejection, disconnected rooms, and blocked apertures. Compare shipped geometry against declared exact interface points rather than relying only on the current bounded float-to-lattice search.

**Accept:** valid square, triangle, rectangle, vertical-core, and hybrid-dock fixtures pass. Deliberately off-lattice sockets, a 17° C12 yaw, a sealed door, a stair capped by solid floor, an elevator stopping between floors, and an overlapping foundation each fail for the stated reason. Legacy per-piece checks remain unchanged.

**Receipt:** `out_sand3d/receipts/c12_urban_assembly_gate.txt` plus the contract scene and positive/negative fixture results.

## WO-C12-011 — RCI shape grammar and furnished floor-plan packs

**Depends on:** WO-C12-010 for multi-room recipes.
**Files:** create focused generators prefixed `c12_rci_` and reusable recipes under `sand3d/recipes/rci/`; create `delivery/rci-shape-grammar/`.

**Build:** useful, non-monument shape families rather than more facade wallpaper:

- Residential: 3 m × 6 m shack, 6 m × 6 m cottage, 6 m × 9 m Long Drive loot house, 3 m-party-wall row house, and 12 m × 12 m compact apartment stair core.
- Commercial: 6 m × 9 m shop, 9 m × 12 m diner, 12 m × 12 m office floor, and 6 m-wide service/frontage modules.
- Industrial: 9 m × 12 m workshop, 12 m × 18 m warehouse, loading-dock edge, utility pad, and silo/service corner.

Every recipe has explicit front, rear/service access, room partitions, floor openings, roof interface, and a small deterministic furniture set. Provide light/medium/dense variants by changing plan and height, not only color.

**Accept:** every shown exterior and interior personnel door opens into a real usable space; stairs reach an uncapped landing; loot furniture does not seal the entrance; service vehicles can reach industrial loading edges; neighboring row houses close exactly; each zone reads by silhouette and plan before materials are applied.

**Receipt:** one furnished assembly per family, exact recipe, collision traversal report, and plan/axonometric renders.

## WO-C12-012 — Rust-to-skyscraper skin and shape compatibility packs

**Depends on:** existing Kolmogorov pipeline; compatible pieces from WO-C12-011 may use placeholder materials until both orders land.
**Files:** create material inputs and receipts under `renders/kolmogorov/urban-expansion/`, tiles under `out/textures/kolmogorov/urban-expansion/`, and `delivery/urban-skins/`.

**Build:** three coordinated packs with shared UV density and interchangeable geometry:

1. **Rust / Long Drive:** weathered clapboard, plywood, rusted corrugated steel, rough fieldstone, cracked stucco, sun-bleached asphalt, worn diner enamel.
2. **Urban / hotel / tower:** pale precast, dark brick, brushed aluminum, blue-green glazing, stone lobby tile, warm hotel wood, chain-hotel accent colors.
3. **Cold / marine / civic:** layered ice blocks, packed snow, wet dock timber, galvanized steel, bridge concrete, bleacher aluminum, court paint.

Include at least three deterministic color/wear variants for the most reused shack, house, shop, warehouse, hotel, and bridge skins. Use LoRA studies for surface identity while keeping geometry-authored doors, mullions, railings, stairs, and openings.

**Accept:** no fake door or window is baked into a skin; tiles show no visible seam at 1 m UV density; adjacent swapped skins retain identical bounds and sockets; zone and material read at 40 m; every generated image and final tile has provenance; existing source programs and GLBs remain untouched, and material-only variants ship as new IDs/files with identical POSITION accessor bytes and bounds.

**Receipt:** compatibility matrix, swatch contact sheet, seam renders, texture manifests, and material-only gate results.

## WO-C12-013 — Realistic large igloo and ice-dome set

**Depends on:** WO-C12-010; cold skins from WO-C12-012 are optional for the first geometry pass.
**Files:** create `c12_igloo_*` programs, an `igloo_9m` assembly recipe, and `delivery/igloo/`.

**Build:** a realistically scaled faceted ice home with a 9 m-class interior, not a cartoon cap. Use a C12 twelve-sector base, stacked tapering ring courses with integer-mm heights and exact lattice radii, a closed crown, a low entrance tunnel, an articulated inner door or removable snow-block plug, a raised sleeping platform, a cold-storage niche, and a vent opening. Provide smaller storage-dome and connecting-tunnel variants using the same course language.

**Accept:** a standing player fits through the entrance and main chamber; the dome is closed except authored ventilation/entry apertures; no unsupported floating courses or interior collider slabs seal the chamber; sector seams meet exactly; door/plug sweep is clear; interior furniture is usable; the silhouette reads as a substantial ice dwelling in flat white material before textures.

**Receipt:** 12-sector closure, course-by-course seam table, interior clearance/traversal, door operation, and exterior/interior renders.

## WO-C12-014 — Pile docks with a C12 shore root and SO(3) water layout

**Depends on:** WO-C12-010.
**Files:** create `dock_*` programs, `sand3d/recipes/marine/dockRecipes.json`, a marina assembly, and `delivery/marina-docks/`.

**Build:** 3 m × 3 m and 3 m × 6 m rectangular deck bays, four-pole underwater foundation frames with one pile at each declared corner, adjustable pile-bed feet, bracing, shore transition, gangway, cleats, ladders, bumpers, and end/T/finger-dock modules. Keep the landward root C12-exact. Permit arbitrary SO(3) yaw and placement for the water-side run; do not require triangles. Optional triangular infill may exist only where a C12 marina plan genuinely benefits from it.

**Accept:** every four-pile frame has exactly four structural corner piles and visible underwater embedment; deck top and gangway meet without a lip; pile and brace colliders match the visible structure; boats retain clearance beside fingers; a 17° water-side dock passes as `c12-hybrid` while the same 17° claim on a pure C12 piece fails; repeated bays preserve deck level and pile spacing.

**Receipt:** shore-root exactness, SO(3) transform round trip, underwater side view, deck traversal, and straight/T/finger marina assembly.

## WO-C12-015 — Stackable stone beach stairs and handrails

**Depends on:** WO-C12-010.
**Files:** create `c12_stone_stair_3x6`, `c12_stone_landing_3x3`, matching rail/end/footing programs, a hill assembly, and `delivery/beach-stairs/`.

**Build:** a 3 m-wide, 6 m-run stair with 20 risers at 150 mm and 300 mm going for an exact 3 m rise. Add 3 m × 3 m landings, switchback connection, stackable foundation/pier feet, continuous stone or metal handrails, and ground-conforming end pads. Preserve exact sockets at the top and bottom so a parking lot, hillside run, and beach landing can be composed without hand-nudged geometry.

**Accept:** tread colliders match all 20 steps; top and bottom circulation heights agree exactly; handrails remain continuous across modules and do not block the walking width; two stacked flights reach a 6 m rise with a landing; the assembly can be embedded into a hill without floating feet or sealing the bottom exit.

**Receipt:** rise/run table, parking-lot-to-beach traversal, switchback seam renders, and close-camera rail/footing proof.

## WO-C12-016 — C12 bleachers and stadium stands

**Depends on:** WO-C12-010.
**Files:** create `c12_bleacher_*` programs, parameterized recipes under `sand3d/recipes/stands/`, and `delivery/bleachers/`.

**Build:** straight 3 m bays, exact 30° inner/outer wedges, triangular infill where the plan requires it, stepped aisles, seat/bench variants, rear and side guardrails, accessible deck bays, and support frames. Compose rectangles, U shapes, race-track bends, and polygonal football stands from the same modules. “Any shape” means any assembly expressible by these declared straight/wedge/triangle interfaces, not an unsupported promise of arbitrary freeform curves.

**Accept:** seat and tread elevations stay continuous around a closed 12-sector bend; wedge seams close exactly; aisles remain walkable; no seat collider fills an aisle; rails follow the exposed perimeter only; a race-track corner and rectangular grandstand both assemble from stock modules without custom vertex edits.

**Receipt:** closed-bend exactness, seat/aisle collision audit, perimeter-rail audit, and top/perspective renders of two materially different layouts.

## WO-C12-017 — Shared C12 bridge deck, sidewalk, fence, and pier family

**Depends on:** WO-C12-010 and the road interface from WO-C12-003.
**Files:** create `c12_bridge_*` programs, shared bridge recipes, and `delivery/bridge-core/`.

**Build:** 3 m × 6 m vehicle deck bays, separate pedestrian sidewalk edges, outer fences, curb transitions, expansion joints, piers/pile caps, modular towers/pylons, and cable/truss mount sockets. Keep road centerline metadata compatible with `@khr3/roads`. Use repeated spans for length and stacked/braced modules for tall pylons; do not create a monolithic “huge bridge” asset.

**Accept:** deck crown and sidewalk grade continue across bays; vehicle and pedestrian colliders follow their surfaces; fences leave no unguarded outer gaps; road and foot traffic do not share a sealed curb transition; piers align under declared bearings; a three-span assembly passes road tangent, deck seam, and clearance checks.

**Receipt:** span/elevation table, road and sidewalk traversal, bearing alignment, and socket-overlay renders.

## WO-C12-018 — Creek and river bridge assemblies

**Depends on:** WO-C12-017.
**Files:** create focused creek/river approach and abutment pieces, two assembly recipes, and `delivery/creek-river-bridges/`.

**Build:** a small 6 m × 9 m-class creek crossing with stone/timber abutments and a longer multi-span river bridge using the shared deck, sidewalk, fence, and pier family. Include road-to-bridge transitions, bank footings, and optional pedestrian-only narrow variants.

**Accept:** both banks connect at the authored road heights; no approach step or invisible ramp is needed; creek banks and riverbed leave water clearance beneath the deck; every span has declared support; a car can cross the vehicle versions and a player can use both sidewalks without collider snags.

**Receipt:** full crossing traversal in both directions, underside/support renders, span counts, and exact assembly recipes.

## WO-C12-019 — Large drawbridge, toll booth, sidewalks, fences, and pylons

**Depends on:** WO-C12-017; runtime mechanics integration uses `khr3/src/joints.ts` and the world runtime.
**Files:** create `c12_drawbridge_*` and `c12_toll_*` programs, a large bridge recipe, `threejs-khr-world/src/core/drawbridgeController.ts`, and `delivery/drawbridge-crossing/`.

**Build:** twin or single bascule leaves with named revolute joints, real counterweights, bearings, locking rests, a composed multi-span crossing, modular tall pylons, continuous sidewalks and outer fences, plus a 3 m × 3 m toll booth with an enterable door, service window, roof, and articulated lane barrier. The moving leaf and barrier need live physics joints and collision, not only preview animations.

**Accept:** leaves move through declared limits without hitting sidewalks, toll structures, or fixed spans; traffic is blocked when a leaf is not seated; the deck is traversable only in the closed/locked state; barrier sweep does not hit the booth or lane collider; the toll booth interior is genuinely enterable; the large bridge remains a module recipe with no oversized single-piece lattice shortcut.

**Receipt:** joint axis/limit/drive dump, open/seated/closed state proof, collision sweep samples, car/pedestrian closed-state traversal, and four mechanism renders.

## WO-C12-020 — Urban roof, roof access, and service-deck kit

**Depends on:** WO-C12-010.
**Files:** create `c12_roof_urban_*` programs, roof assembly recipes, and `delivery/urban-roofs/`.

**Build:** flat square/triangle roof cassettes, parapets, coping, drains, walkways, HVAC curb modules, skylight bays with real glazing, and a 3 m × 3 m roof-access bulkhead with stairs and a working door/hatch. Treat the requested “floodplan” as a roof/floor-plan access module; no floodplain or water-simulation feature is implied by this order.

**Accept:** roof-access stairs emerge through a real floor opening into an enterable bulkhead; the door/hatch opens without intersecting parapets; parapets guard exposed edges while leaving authored drainage paths; rooftop service props do not block the exit; square and triangular roof plans close without uncovered slots.

**Receipt:** roof-plan seam proof, interior-to-roof traversal, hatch/door sweep, drainage/edge audit, and day/side/top renders.

## WO-C12-021 — Fully modular C12 skyscraper structure

**Depends on:** WO-C12-010 and WO-C12-020. Coordinate reserved shaft dimensions with WO-C12-025/026, but use the tower's real stairs for structural-shell traversal until that machinery lands.
**Files:** create `c12_tower_*` structural programs, tower recipes under `sand3d/recipes/skyscraper/`, and `delivery/skyscraper-structure/`.

**Build:** repeatable 3 m structural bays, 6 m/9 m floor cassettes, columns, transfer floors, stair/elevator voids, service core, curtain-wall bays, setbacks, roof crown, and foundation/podium transitions. Assemble a 12-storey demonstration tower entirely from exact C12 modules. Keep `skyline_tower_6x6` and similar background props separate from this enterable tower family.

**Accept:** all 12 occupied floors have structural support, headroom, reachable circulation, real exterior apertures, and no accidental solid floor over a stair/lift void; repeated storeys are resource-efficient instances; setbacks preserve C12 sockets; roof access works; every visible personnel door in the demonstration is functional.

**Receipt:** storey-by-storey interface table, exact recipe, full vertical traversal, instance/resource counts, and cutaway/exterior renders.

## WO-C12-022 — Skyscraper offices, services, and furnished floor packs

**Depends on:** WO-C12-021.
**Files:** create `c12_tower_interior_*` programs, deterministic floor-plan recipes, and `delivery/skyscraper-interiors/`.

**Build:** lobby/retail podium, open office, cellular office, meeting room, corridor, restroom, utility/service room, and rooftop mechanical floor packs. Include stairs, doors, partitions, desks, seating, storage, lighting fixtures, and service access. Use repeatable floor recipes with controlled variation instead of manually furnishing one photogenic floor and leaving the rest empty.

**Accept:** every occupied demonstration floor has a usable furnished plan and a route to vertical circulation; doors and corridors retain clearance; furniture does not intersect glazing or block exits; two floor recipes produce visibly different but deterministic offices; dense floors remain within declared node/triangle/resource budgets.

**Receipt:** at least three distinct furnished floor plans, route/clearance audit, deterministic regeneration comparison, and interior cutaway renders.

## WO-C12-023 — Chain-hotel shell, porte-cochère, and lobby

**Depends on:** WO-C12-010 and WO-C12-011.
**Files:** create `c12_hotel_*` shell/lobby programs, a hotel recipe, `threejs-khr-world/src/core/hotelEntranceController.ts`, and `delivery/chain-hotel-shell/`.

**Build:** a recognizable chain-hotel silhouette with 6 m/9 m room bays, large glazed lobby windows, real automatic entrance doors, a drive-under porte-cochère with luggage unloading space, awning/fascia variants, reception desk, luggage carts/storage, lounge seating, restrooms, and clear routes to elevators and room corridors. Provide two tasteful chain identities through geometry accents and swappable skins.

**Accept:** a car fits beneath the porte-cochère without striking columns or the luggage path; passengers can unload and reach the lobby under cover; entrance doors open before the player reaches the aperture; lobby luggage/service routes do not cross solid furniture; all exterior and service doors shown in the hotel shell operate.

**Receipt:** vehicle-height/turning envelope, guest and luggage traversal, automatic-door operation, and street/lobby/luggage-area renders.

## WO-C12-024 — Hotel guest rooms, large windows, and working curtains

**Depends on:** WO-C12-023.
**Files:** create `c12_hotel_room_*`, `c12_curtain_*`, and furnishing programs; create guest-floor recipes and `delivery/hotel-guest-floors/`.

**Build:** a repeatable 6 m × 9 m guest-room bay with a real entrance, bathroom, luggage bench, bed, desk, lighting, and large exterior window. Add curtain rails with separate left/right fabric panels or faceted folds driven by named prismatic joints, including sheer and blackout variants. Provide accessible-room and adjoining-room layouts without changing the exterior bay contract.

**Accept:** curtains open and close across the full authored window without passing through the wall, bed, or glazing; the window remains geometrically real in both states; entrance and bathroom doors remain usable with luggage placed; room-corridor thresholds are flush; a furnished guest floor regenerates deterministically with room variants.

**Receipt:** curtain joint limits and sweep proof, open/half/closed renders, bathroom/entry clearance, and guest-floor traversal.

## WO-C12-025 — Glass-shaft KHR physics elevator

**Depends on:** WO-C12-010; building integration follows in WO-C12-021/023.
**Files:** create `c12_elevator_*` programs, `threejs-khr-world/src/core/elevatorController.ts`, focused runtime tests beside the controller, and `delivery/glass-elevator/`.

**Build:** compact 3 m × 3 m and panoramic 6 m × 6 m glass shaft modules, a collidable cab, guide rails, landing frames, folding/sliding cab and landing doors, call/floor controls, and a named vertical prismatic `elevator_lift` joint with authored limits and linear drive. Use `khr3/src/joints.ts` motor targets for actual joint-driven travel. A translation animation alone does not satisfy the mechanics requirement.

**Accept:** cab stops flush at each declared storey; doors open only when the cab is at the corresponding landing and interlocked shut; cab travel is blocked while its doors are open; folding/sliding leaves clear passengers and shaft glass; a player and a luggage cart can enter, ride at least three storeys, and exit without tunneling, jitter, or falling through the cab; repeated calls and direction changes remain stable; glass provides the intended panoramic view.

**Receipt:** body/joint/drive metadata dump, three-storey ride log with floor errors and joint coordinates, door-interlock tests, reload/resource stability, and shaft/cab/door close-camera renders.

## WO-C12-026 — Exact 3 m × 9 m C12 escalator

**Depends on:** WO-C12-010.
**Files:** create `c12_escalator_3x9`, landing/balustrade variants, `threejs-khr-world/src/core/escalatorController.ts`, an assembly recipe, and `delivery/escalator/`.

**Build:** a 3 m-wide, 9 m-long, 3 m-rise escalator with a true 30° central incline. The incline has 6 m slope length and `3000√3 mm` horizontal projection; the remaining horizontal length is divided into exact upper/lower landings. Add step-chain visuals, balustrades, handrails, comb plates, direction control, and a rideable conveyor surface. Prefer synchronized tread visuals plus a bounded conveyor/controller over dozens of dynamic rigid-body steps.

**Accept:** the 3 m × 9 m footprint snaps without approximate scaling; upper and lower floors meet the comb plates exactly; a standing player rides both directions while remaining supported; step visuals do not sink through landings; balustrades prevent side falls without blocking entry/exit; reversed direction does not invert collider behavior or strand the player.

**Receipt:** exact slope/run derivation, up/down ride logs, landing-clearance checks, repeated ride stability, and side/cutaway/close-step renders.

## WO-C12-027 — Urban one-offs, sports props, and snap-where-useful court kit

**Depends on:** existing prop gates; C12 court pieces use WO-C12-010.
**Files:** create focused `urban_*` and `court_*` programs, a street/sports dressing recipe, and `delivery/urban-props-sports/`.

**Build:** light poles, traffic/pedestrian signals, utility cabinets, bike racks, parking meters, bollards, trash/recycling pairs, basketball hoops, scoreboard, benches, and a modular outdoor basketball court. Use C12 for 3 m × 3 m and 3 m × 9 m court strips, painted key/lane markings, fence edges, and hoop mount pads where exact layout helps. Keep poles, hoops, and other true one-offs as metric props with typed mounts instead of forcing decorative geometry onto a lattice.

**Accept:** court strips form a regulation-inspired rectangular half/full court with continuous paint and no z-fighting; hoop height and backboard placement are measured from shipped geometry; players can move beneath the hoop without hitting invisible oversized bounds; light poles and props preserve sidewalks and vehicle lanes; every prop is correctly labeled C12, C12-hybrid, or metric.

**Receipt:** court plan/dimension table, hoop close-up, lane-clearance audit, and dressed street/court assembly renders.

## WO-C12-028 — Deterministic furnished-neighborhood MCP generator

**Depends on:** WO-C12-010, WO-C12-011, and usable runtime recipe exchange from WO-C12-007.
**Files:** create a focused MCP adapter in the existing world-runtime server/tool location, `threejs-khr-world/src/core/neighborhoodGenerator.ts`, operation schemas, tests, and `delivery/neighborhood-mcp/`.

**Build:** four explicit operations: `generate_neighborhood`, `edit_neighborhood`, `scaffold_neighborhood`, and `validate_neighborhood`. Accept seed, bounds, road graph, RCI mix, density, furnishing level, palette/skin pack, and expected world revision. Return an exact recipe, asset references, warnings, and validation receipts. Edits are revision-checked and idempotent; scaffold can emit structure only, while generate includes interiors and furniture by default. Reuse `@khr3/c12` planning and exact pose serialization rather than inventing a second snap system.

**Accept:** the same request and seed produce equivalent exact recipes; changing one lot does not regenerate unrelated lots; stale revisions are rejected without overwriting newer work; generated neighborhoods contain enterable furnished buildings, functional doors, road/service access, and no overlaps; invalid asset references fail before scene mutation; a warm-cache 16-building mixed-use neighborhood has measured recipe-generation and scene-ready times recorded on the owner's machine, with no unmeasured claim of “instant.”

**Receipt:** operation examples, determinism/idempotency/revision tests, 16-building validation report, measured timings, resource counts, and before/after edit renders.

## WO-C12-029 — Enterable hotel-and-tower vertical city slice

**Depends on:** WO-C12-012, 020 through 026, and 028; bridges/stands/docks can join later as adjacent expansions.
**Files:** create `sand3d/programs/c12_scene_vertical_city.py`, the exact world recipe, and `delivery/vertical-city/`.

**Build:** one coherent district containing an enterable 12-storey tower, chain hotel with porte-cochère and furnished guest floor, real lobby, glass elevator, escalator, roof access, street props, and a small basketball court. Generate the initial recipe through the neighborhood MCP path, then reload that exact recipe in the world runtime. Keep drawbridge, marina, igloo, and bleachers as separate proof scenes unless performance headroom is measured.

**Accept:** a player can drive under the hotel awning, unload, enter the lobby, ride the escalator and glass elevator, cross furnished floors, open room and roof doors, operate curtains, and reach the court without a teleporter or fake aperture. Repeated recipe reloads preserve exact poses, joint state initialization, materials, and bounded resource counts. Every included building is enterable; any background-only tower is explicitly excluded from the playable inventory.

**Receipt:** end-to-end traversal, all moving-part checks, MCP generation/reload equivalence, frame/resource measurements, and street/lobby/guest-room/elevator/roof/court renders.

---

## 7. Suggested claim order

**First parallel wave:** 010 must land first; then 011, 012, 013, 014, 015, 016, 017, 020, and 027 are mostly separable.
**Second wave:** 018, 019, 021, 023, 024, 025, and 026 as their dependencies become available.
**Integration wave:** 022, 028, then 029.

The queue is deliberately deep. Finish the gate, finish the piece, finish the assembly, leave the receipt. No fake doors, no fake C12, no fake physics.

---

## 8. Final implementation receipt — 2026-11-30

WO-C12-010 through WO-C12-029 are implemented in this batch. The urban queue contains **146 assets**: **132 C12/C12-hybrid pieces** and **14 metric one-offs**. The metric set is the eight `urban_props`, three `sports_props`, and three pieces explicitly labeled `metric_prop` (the hotel luggage cart, roof HVAC, and roof drain).

### Fresh verification totals

- Full CubicWave build: **415/415 pieces PASS**; every shipped GLB is Khronos **VALID**.
- Exact urban C12/C12-hybrid sweep: **132/132 PASS**. Per-piece receipts and the combined output are under `out_sand3d/receipts/`; the combined receipt is `registered_c12_urban_all.txt`.
- Exact recipe validation: **49/49 assets PASS**. The tower/hotel assembly audit passed **85/85 checks**.
- Runtime suite: **123/123 tests PASS**. The focused mechanism rerun passed **77/77 tests**; TypeScript lint and the Vite production build passed.
- Generic articulated audit: **41/41 assets**, **174/174 structural joints**, **174/174 moving joints**, **348/348 endpoints**, and **52,836/52,836 disposed resources** passed. Receipt: `delivery/urban-khr-audit/report.json`.
- Real browser mechanism harness: **4/4 PASS**, including an Ecctrl player and luggage on the elevator, escalator rides, and the drawbridge sequence.
- Vertical city: three stable load/dispose cycles, each with **625 instances**, **54 unique GLBs**, **4,633 meshes**, **3,237 bodies**, **4,411 colliders**, and **118 joints**. Both elevators visited floors **0 → 2 → 1 → 0**, with maximum floor error below **15 mm** and zero unsafe moving frames. Both escalators completed up/down rides; the hotel entrance opened and closed; all **six curtain packs / twelve joints** passed open, half, and closed checks with worst error below **0.04 mm**. All **13 traversal routes** passed, including six guest rooms, four furnished RCI interiors, and the **146-waypoint** twelve-storey roof climb. `verification-report.json` records `overall: "passed"`, with empty `staticOnly` and `notRun` lists.
- Neighborhood proof: **16 lots**, **8 real GLB templates**, one-lot edit preserving the other **15 root identities**, and three clean reloads. Latest cold scene-ready measurement was **67.733 ms**; four-sample mean end-to-end time was **52.298 ms**. Receipt: `delivery/neighborhood-mcp/receipts/real-scene-proof.json`.

### Scope boundary

These receipts prove the shipped geometry, exact recipes, real Three/Rapier mechanism behavior, browser controls, dynamic-capsule traversal, and bounded resource lifecycle. They do **not** claim a general-purpose game ECS, final production player-controller integration, GPU-upload profiling, or a drivable-car hotel-arrival sequence. Those remain integration work outside this batch; no static-only or unrun item is hidden in the vertical-city receipt.
