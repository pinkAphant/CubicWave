# C12 Blocks Maker Factory: Creative Build Orders

**Home:** CubicWave, Bot Heaven  
**Owner:** CAD KIMI and every builder who picks up a work order  
**Mission:** Build a joyful, exact, reusable city kit with real geometry, real physics, memorable silhouettes, and a distinctive Kolmogorov surface language. Every finished piece should make the world more useful, more beautiful, and more fun to explore.

**Creative direction:** RuneScape readability, Majora’s Mask silhouette, Crazy Taxi color, GTA III streets, Shinobi rooflines, Rust construction clarity, and The Long Drive’s roadside charm, delivered as crisp Dreamcast++ / PS2 geometry. Architecture, people, and vehicles share the paid Kolmogorov Krea 2 LoRA aesthetic: blunt faceted forms, dense chunky point-sampled detail, clear daylight, confident color, and instantly readable shapes.

**Working spirit:** Dream generously. Build precisely. Test everything. Celebrate the receipt.

## 1. Proven foundations to build on

- **C12:** `khr3-c12` supplies `Z[1/2, sqrt(3)]`, twelve 30° yaws, exact socket transforms, 3 m squares, and equilateral triangles.
- **Geometry and export:** CubicWave’s `sand3d/queue.json`, `sand3d/build_and_check.py`, `tools/verify_kit.py`, and `tools/validate_external.sh` provide dimensional, triangle-budget, byte-level, and Khronos validation.
- **Runtime:** `@khr3/core` owns GLB loading, colliders, joints, mass properties, cloning, and static compounding. `@khr3/roads` owns arc-length roads and frontage. `@khr3/c12` owns placement and settlement planning.
- **Exact recipes:** `threejs-khr-house/src/engine/houseRecipes.ts` serializes complete `poseToJSON` values. Reuse that representation for reliable exchange.
- **Closure proof:** `tools/c12_ring_closure.mjs` proves six-triangle closure and the fae crown’s lattice alignment. Keep this proof in the acceptance loop.
- **Local visual production:** Draw Things and Krea 2 Turbo run the three paid Kolmogorov LoRAs on the owner’s M1 Pro. The local weights, prompts, presets, sample renders, and texture outputs live under `Kolmogorov-LoRA/` and `renders/kolmogorov/`.

## 2. Exact-math and craftsmanship rules

1. Store C12 poses as `PiecePoseJSON` / `ExactJSON`: `(a + b√3) / 2^k`, with decimal integer strings and non-negative integer `k`. Canonical poses remain exact from authoring through runtime reload.
2. Author axis-aligned dimensions in integer millimetres. Author irrational dimensions as formulas such as `3000 * sqrt(3) / 2`. Decimal dimensions in manifests are display metadata.
3. Use right-handed SI: `+Y` up, `+Z` forward, yaw `0` facing `+Z`, and yaw indices `0..11`. Runtime scale is exactly `[1,1,1]`; placement belongs in node transforms.
4. Sockets declare `kind: "edge" | "top" | "cell"`, an exact midpoint, and a C12 yaw. Every public socket has a named mechanical purpose.
5. Preserve joint pivot, axis, limits, drive, role, mass, center of mass, and collider ownership in the manifest and exported GLB. A moving leaf is dynamic geometry with a real joint and a satisfying interaction.
6. Keep the current Sand3D and KHR validation gates. Add C12 gates beside them so millimetre assets and `√3` assets share one reliable kit.
7. Reuse generators, recipes, physics helpers, and validators. Add focused code where a new capability creates clear value.
8. Use the Kolmogorov architecture LoRA for buildings, streets, props, and material sheets; the people LoRA for inhabitants; and the vehicle LoRA for cars, trucks, scooters, and mobile props. Mixed scenes may combine compatible LoRAs at measured strengths.
9. Generated skins use seamless, point-sampled, low-frequency-readable textures with stable texel density. Geometry carries the silhouette and functional detail; textures add material identity, wear, color rhythm, and delight.

## 3. Shared part-manifest extension

Add a versioned `c12` object to each eligible `queue.json` entry:

```json
{
  "schema": 1,
  "kind": "FoundationTriangle",
  "origin": "socket-center",
  "sockets": [
    { "name": "edge-south", "kind": "edge", "pose": [[["0","0",0],["0","0",0],["0","0",0]], 0] }
  ],
  "body": { "role": "structure", "massKg": 0, "collider": "authored-convex" },
  "joints": [],
  "triBudget": 400,
  "provenance": { "generator": "sand3d/programs/example.py", "revision": 1 }
}
```

The example shows tuple shape only. Use `poseToJSON` output from the actual part definition. Include `collisionPolicy` when using stock C12 proxies, `derived-convex-hull`, or `derived-trimesh`. Dynamic leaves use collision suitable for articulated geometry.

## 4. Work orders

### WO-C12-001: Contract and gates

**Build:** `sand3d/c12_gate.py` plus schema validation for the manifest extension. Support exact C12 coordinates and legacy integer-millimetre assets in one clear contract.

**Accept:** six-triangle ring closure, twelve yaw transforms, square/triangle mixed closure, `canPlace` overlap rejection, exact JSON round trip, unchanged legacy kit checks, and Khronos validation. Exact C12 coordinates are canonical; integer millimetres remain valid when exactly representable.

### WO-C12-002: Complete the structural click-clack core

**Build or audit:** square/triangle foundations, floors, flat/shed/gable roofs, half/low walls, stairs, straight walls, doorway/window bays, roof triangles, and triangular collars. Include the fae roof collar that closes the V-notches and gives the cap a continuous, satisfying seat.

**Accept:** every exterior edge exposes the correct socket; floors are walkable; roofs cover their pads; doorframes have real apertures and articulated leaves where specified; the fae collar has a clean continuous seat. Keep the fae door below 800 triangles or record a justified budget revision before adding detail.

### WO-C12-003: Road-first SimCity 3000 street kit

**Build:** 3 m and 6 m straight streets, 30°/60°/90° turns, T and X junctions, cul-de-sacs, sidewalks, curbs, driveways, bridge spans, bridge piers, retaining walls, and road-to-lot transition pads. Road modules carry centerline metadata consumable by `@khr3/roads`; the building edge remains C12-exact.

**Accept:** junctions weld cleanly; centerline tangents agree across sockets; curb height and road crown are continuous; roads and foundations cooperate; bridge colliders match the deck; 2×2 and T/X assemblies pass seam renders. Terrain conformance belongs to the runtime road evaluator so street meshes remain reusable.

### WO-C12-004: RCI development families

**Build three families with light, medium, and dense variants:**

- **Residential:** welcoming Rust/RuneScape cottages, row houses, compact apartments, real floors, stairs, doors, and roofs.
- **Commercial:** lively GTA III/Crazy Taxi shops, diners, offices, awnings, signs, display bays, service entrances, and drive-through pads.
- **Industrial:** readable warehouses, workshops, silos, loading docks, fenced utility pads, vents, stacks, and service roads.

**Accept:** front, rear, and service access are explicit; building OBBs respect road clearance and setbacks; dense variants remain readable and low-poly; interiors are enterable where doors are shown. Each family includes a coherent block assembly that demonstrates how the pieces enjoy working together.

### WO-C12-005: Roadside and utility parts

**Build:** streetlights, traffic signals, stop/yield signs, bus stops, power poles, transformers, hydrants, water nodes, fuel pumps, charging pads, guardrails, barriers, dumpsters, planters, and charming Long Drive roadside props. Include a fae mailbox, lantern, fence, or stepping-stone prop as a playful style outlier.

**Accept:** road-edge sockets and service-connection points are named; collision matches silhouettes; props preserve drive lanes and door swings; utility nodes expose typed metadata for future power/water simulation. Use deterministic variation to create rhythm, surprise, and a strong sense of place.

### WO-C12-006: Kolmogorov geometry, skins, and materials

**Build:** a shared palette, bevel rules, texel-density guide, flat/controlled shading, roofline silhouettes, readable entrances, LOD1 impostors, and a local Krea 2 texture pipeline. Use the three paid LoRAs as the default visual language for Sand3D skins and generated material studies.

**Local flow:** `tools/kolmogorov_generate.py` wraps Draw Things, selects the correct LoRA for each subject, records prompts and seeds, and writes generation receipts. `tools/kolmogorov_texture.py` turns approved generations into seamless, point-sampled material tiles and a manifest for constructed Sand3D assets.

**Accept:** entrances read at 40 m; zone type reads by silhouette and material rhythm; textures tile cleanly at the kit’s declared density; surfaces stay readable under clear light; basic recognition works without normal maps. Deliver orthographic front/side/top, perspective, wireframe, socket-overlay, and material-swatch renders from shipped GLBs.

### WO-C12-007: Runtime integration and exact recipe exchange

**Build:** export manifest + GLB + a compact recipe fragment for each assembly. Preserve exact poses, physics tags, joints, roles, collision policy, material provenance, and source provenance. Use `threejs-khr-house` recipe semantics and KHR3 GLB extensions.

**Accept:** `loadKhrGlb` reload verifies expected visual nodes, colliders, mass properties, joint axes, limits, drives, materials, and finite transforms. Export/import/export produces equivalent data. Static compounds use KHR3’s single-body optimization; articulated pieces retain real joints. Imported assets retain their authored floors, anchors, mass, sockets, and texture references.

### WO-C12-008: One polished vertical city slice

**Build:** one deterministic block containing a road junction, light residential cottages, a medium commercial corner, a small industrial service pad, utilities, and one fae/hex lodge. Compose through the same manifest used by single-piece gates and dress it with the Kolmogorov material family.

**Accept:** Khronos VALID; exact C12 closure; collision traversal on foot and by car; open/close every moving door; welcoming usable entrances; grounded foundations; clean road seams; stable resource counts after repeated scene reloads. Ship the scene, manifest, recipe, validation output, texture manifest, and four comparison renders.

### WO-C12-009: People, vehicles, and street life

**Build:** a coordinated starter cast and vehicle family using the people and vehicle LoRAs for concept, skin, and color studies. Translate the approved studies into efficient Sand3D geometry with readable poses, wheels, glazing, lights, and functional runtime metadata.

**Accept:** each character and vehicle reads at gameplay distance; people share the city’s proportions and palette; vehicles preserve named wheel nodes, collision ownership, seating, steering, and engine contracts; repeated assets retain deterministic variation. Deliver a lively street-corner proof with architecture, people, vehicles, and props sharing one visual world.

## 5. Definition of done for every part

1. Generator source and manifest revision exist.
2. Dimensions and triangle budget pass.
3. Exact C12 sockets and yaw pass where applicable.
4. GLB byte and Khronos checks pass.
5. Collision, mass, joint, and interactivity checks pass.
6. Socket-overlay and close-camera renders pass.
7. Assembly seam test passes with clean joins and stable shading.
8. Skins record their LoRA, prompt, seed, source image, tile size, and texel density.
9. KHR3 reload and semantic validation pass.
10. Resource disposal and repeat-export checks pass.
11. The part adds utility, character, or joy to the city slice.

## 6. Runtime collaborations ready for the world owners

- Replace custom water duplication with Kolmo `0.10.0` clipped-hull physics and Ecctrl `WATER`; share `WaveField` uniforms and physics time.
- Preserve complete exact poses in `threejs-khr-world` capture using the house silo’s recipe implementation.
- Add road graph topology and RCI operations before traffic, demand, and growth simulation.
- Move edited terrain/chunk work off the pointer-critical path with deltas, revisioned workers, and chunk caches.
- Evaluate CDLOD for free X/Z exploration. Keep the continuous road/lot grading function as the source of sampled terrain.
- Add `maath@0.10.8` for presentation-only damping and use Drei helpers where they simplify UI, camera, and resource code while preserving physics contracts.

## 7. The factory promise

Pick a work order, make something excellent, and leave a receipt the next builder can trust. The factory has room for ambitious architecture, expressive people, characterful vehicles, rich materials, and playful mechanisms. Exact math gives the creativity a strong foundation; the Kolmogorov look gives the world a voice that is unmistakably ours.
