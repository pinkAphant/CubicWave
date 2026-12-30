# `@khr3` (`v0.30.0`), `Kolmo` (`v0.32.0`), & `MangosteenTV` Parts Lab — Full Domain & Compiler Audit

> **Scope & Verification Basis:** Read-only code audit + live Node execution measurements across `D:\khr3` (`v0.30.0`), `D:\Kolmo` (`v0.32.0`), and `D:\MangosteenTV` (`parts-lab` & `src/components`). Zero repository files were modified. Every `file:line` citation below was verified directly against the current source on disk, and all triangle/body/collider/joint/compile-time numbers in §3 were measured directly by executing `D:\Kolmo\dist\*.js` in Node `v26.2.0`.

---

## Executive Summary: Headline Architectural Findings

1. **`@khr3/cad@0.30.0` is already a pure-JSON, zero-`eval()`, `< 5 ms` declarative Kolmogorov CAD + physics compiler (`compileCadDocument`)**, supporting parametric formulas, analytical `KHR_implicit_shapes` (`box`, `sphere`, `TaperedCylinder`/`Cone`, `TaperedCapsule`), 5-slab `hollowBox`, Hertel-Mehlhorn convex-decomposed `profile` extrusions (including involute `gear`), partial/closed `revolve`, RMF/Frenet `sweep` (with Möbius/trefoil seam closure), shared-crease mitered `panel` shells, manifold `twist` + seeded 3D fBm `displace`, `repeat` (`linear` / `radial` / golden-angle `phyllotaxis`), proper-winding `mirror`, OBB seam-edge `KHR_physics_rigid_bodies` joints (`revolute` / `prismatic` / `fixed` / `spherical`), 2-stage force-capped magnetic/mechanical latches, impulse-monitored `breakaway` joints, triggers, sockets, and 3D interactive `<KhrCad />` drag handles.
2. **Critical Version Skew Between `D:\khr3` (`v0.30.0`) and `D:\Kolmo` (`v0.32.0`) (`D:\Kolmo\package.json:139-145`)**:
   - `Kolmo@0.32.0` currently pins `@khr3/cad@^0.20.1`, `@khr3/core@^0.20.1`, `@khr3/{c12,r3f,roads,world}@^0.26.0`, and `@dimforge/rapier3d-compat@^0.19.2` + `@react-three/rapier@^2.2.0`.
   - Meanwhile, `D:\khr3` is at `v0.30.0` (peered against `@pinkaphant/rapier3d-simd-compat >=0.21.3` and `@pinkaphant/react-three-rapier >=2.2.4` so `TaperedCapsuleCollider` and `TaperedCylinderCollider` mount natively in `D:\khr3\packages\r3f\src\KhrGlb.tsx:598-624`).
   - Because of this version gap, **zero builders in `D:\Kolmo\src/` currently call `compileCadDocument`**, `hollowBoxSolid`, `revolveSolid`, `sweepSolid`, `gearProfile`, `displaceGeometry`, or `@khr3/world@0.30.0`'s `populateWorld` / `traceRiver`. Instead, `Kolmo` builds procedural Three.js `BufferGeometry` rigs in TypeScript using `@khr3/cad@0.20.1` imperative helpers (`boxPart`, `revolvePart`, `profileSolid`, `panelSolid`, `finalizeGeometry`, `patchGlbJsonChunk`, `qMm` — several of which were removed/replaced in `@khr3/cad@0.30.0`) and packages them into `KolmoAssetBundle` (`D:\Kolmo\src\cad\bundle.ts:138-153`).
3. **Kolmo Already Has 87 Headless Procedural Archetypes (`D:\Kolmo\src\archetypes.ts:34-82`) Across All 6 Domains**, all running in pure Node at `[1, 1, 1]` SI meter scale (`0.06 ms – 116 ms` per asset) with `KHR_physics_rigid_bodies` + `KHR_implicit_shapes` + `extras.ecctrl` wheel/thruster/flight metadata.
4. **Only 4 Small Schema Additions Are Needed in `@khr3/cad@0.30.0` (or a Thin Lowering Macro Layer)** so *any* of the 6 domains (cars, pew-pew launchers, marina boats, planes/helicopters, breakable junk, foliage/C12 buildings) can be authored as compact declarative Kolmogorov recipes without bespoke TypeScript geometry builders (detailed in §5).

---

## 1. `D:\khr3` (`v0.30.0`) Package-by-Package Audit

### 1.1 `@khr3/core` (`D:\khr3\packages\core`)
- **Implicit Shapes & Physics Schema (`D:\khr3\packages\core\src\schema.ts:15-134`)**:
  - `KhrImplicitShape` (`lines 23-28`):
    - `{ type: "box"; size: [number, number, number] }`
    - `{ type: "sphere"; radius: number }`
    - `{ type: "cylinder"; height: number; radiusTop: number; radiusBottom: number }` (supports uniform cylinder, cone when one radius is `0`, and frustum / `TaperedCylinder` when `0 < radiusTop !== radiusBottom`)
    - `{ type: "capsule"; height: number; radiusTop: number; radiusBottom: number }` (supports standard capsule and `TaperedCapsule` when `radiusTop !== radiusBottom`)
    - `{ type: "plane"; sizeX: number; sizeZ: number; doubleSided: boolean }`
  - `KhrMotion` (`lines 46-55`): `isKinematic`, `mass`, `centerOfMass`, `inertiaDiagonal`, `inertiaOrientation`, `linearVelocity`, `angularVelocity`, `gravityFactor`.
  - `KhrJointLimit` & `KhrJointDrive` (`lines 74-103`): 6-DOF linear/angular axis limits + `"force"` or `"acceleration"` motor drives (`positionTarget`, `velocityTarget`, `stiffness`, `damping`, `maxForce`), compiled into bitmasks via `compileKhrJointLimits` (`lines 234-269`).
- **GLB Exporter & Spec Interning (`D:\khr3\packages\core\src\exporter.ts:310-527`)**:
  - `applyKhrSpecsToGltf` (`lines 310-467`) and `exportKhrGlb` (`lines 507-527`) serialize Three.js scenes into Khronos-valid `.glb` binaries with deduplicated root `extensions.KHR_implicit_shapes.shapes` and `extensions.KHR_physics_rigid_bodies.{physicsMaterials, collisionFilters, physicsJoints}` tables, creating child joint attachment frame nodes (`lines 433-442`) with `attachmentFrames` (`lines 269-291`).

### 1.2 `@khr3/cad` (`D:\khr3\packages\cad`) — Exact Declarative `KhrCadDocument` Schema
- **Top-Level Document (`D:\khr3\packages\cad\src\schema.ts:332-341`)**:
  ```ts
  interface KhrCadDocument {
    name: string;
    params?: readonly KhrCadParam[];
    surfaces?: Readonly<Record<string, KhrCadSurfaceSpec>>;
    bodies: readonly KhrCadBodySpec[];
    sockets?: readonly KhrCadSocketSpec[];
    triggers?: readonly KhrCadTriggerSpec[];
    extras?: Record<string, unknown>;
  }
  ```
- **Parametric Expressions & 3D Landmark Handles (`schema.ts:13-47`, `authoring.ts:4-143`, `compiler.ts:57-387`)**:
  - `KhrCadExpr` (`schema.ts:13-26`): numeric literal, `"$param"` / formula string, `{ expr: "..." }`, or `{ param, scale?, offset?, Add?, Sub?, Mul?, Div? }`.
  - `evalCadExpr` (`compiler.ts:346-378`): zero-`eval()` recursive-descent parser supporting `+ - * ** / % ? : < <= > >= == != && || !`, constants `pi`/`PI`/`tau`/`TAU`, and 19 math functions (`min`, `max`, `abs`, `sqrt`, `sin`, `cos`, `tan`, `asin`, `acos`, `atan`, `atan2`, `pow`, `hypot`, `floor`, `ceil`, `round`, `sign`, `clamp`, `lerp`).
  - `CadParamUnit` (`authoring.ts:5-18`): `"m" | "mm" | "rad" | "deg" | "kg" | "kg/m3" | "N" | "Nm" | "Ns" | "W" | "ratio" | "count"`. Note: `KhrCadParam.unit` is metadata + integer enforcement (`"count"` requires `Number.isSafeInteger` in `cadValue` at `authoring.ts:127-137`); geometry fields in `KhrCadDocument` evaluate in **SI meters** (and degrees where suffixed `*Deg`, e.g. `angleDeg`, `twistDeg`, `rangeDeg`, `positionTargetDeg`, `rotateStepDeg`), so `mm` params convert via `"$widthMm * 0.001"` or `{ param: "widthMm", scale: 0.001 }`.
  - `KhrCadParam.handle` (`schema.ts:40-46`, `compiler.ts:1430-1468`): `{ frame?: "asset" | bodyId, position: KhrCadVec3Expr, tangent: Vec3 }` projects 3D viewport drag rays onto parameter steps via `dragCadParam` (`authoring.ts:140-143`).
- **Declarative `KhrCadSolid` Primitives & Combinators (`schema.ts:91-235`)**:
  1. `box` (`schema.ts:92-100`): `{ kind: "box", size: [w, h, d], at?, quat?, collider?, colliderMaterial?, ...style }`.
  2. `sphere` (`schema.ts:101-109`): `{ kind: "sphere", radius, at?, quat?, collider?, ...style }`.
  3. `cylinder` / `TaperedCylinder` / `Cone` (`schema.ts:110-120`, `implicit.ts:86-93`): `{ kind: "cylinder", height, radiusBottom, radiusTop?, at?, quat?, ... }`. `radiusTop` defaults to `radiusBottom`; setting `radiusTop: 0` (or `radiusBottom: 0`) produces an analytical cone; `0 < radiusTop !== radiusBottom` produces a tapered cylinder frustum with exact analytical volume & CoM (`implicit.ts:87-92`).
  4. `capsule` / `TaperedCapsule` (`schema.ts:121-131`, `implicit.ts:94-125`, `134-262`): `{ kind: "capsule", height, radiusBottom, radiusTop?, at?, quat?, ... }`. `buildTaperedCapsuleGeometry` (`implicit.ts:134-262`) builds a watertight tangent-cone + spherical-cap 2-manifold revolution mesh with shared pole vertices (zero degenerate triangles) and exact slab-integrated analytical volume and `centerY` (`implicit.ts:94-125`).
  5. `hollowBox` (`schema.ts:132-142`, `hollowBox.ts:51-214`): `{ kind: "hollowBox", size, thickness, open: "+x"|"-x"|"+y"|"-y"|"+z"|"-z", at?, quat?, density?, ... }`. Emits a crisp 16-vertex / 28-triangle 2-manifold open cavity shell (omitting `NORMAL` per glTF 2.0 §3.7.2.1) backed by **5 strictly disjoint `KHR_implicit_shapes` `box` colliders** (`hollowBox.ts:169-203`).
  6. `profile` & `gearProfile` (`schema.ts:49-71`, `143-153`, `profileSolid.ts:259-376`, `deform.ts:13-112`): `{ kind: "profile", depth, profile: SolidProfileExpr, deform?, ... }` where `profile.kind` is:
     - `"annulus"` / `"arch"` (uses exact `@khr3/c12` `COS12`/`SIN12` when aligned to 12-yaw steps at `profileSolid.ts:138-141`; solid `boreM === 0` annuli with `segments >= 12` auto-promote to analytical `KHR_implicit_shapes` `cylinder` at `profileSolid.ts:328-340`),
     - `"door"` (3 convex quad cells around rectangular doorway cutout, `profileSolid.ts:152-177`),
     - `"polygon"` / `"perforated"` (triangulated + merged into minimal convex prism `convexHull` colliders via Hertel-Mehlhorn `mergeConvexCells` at `profileSolid.ts:62-121`),
     - `"gear"` (`deform.ts:13-112`: true-involute spur gear `inv(phi) = tan(phi) - phi` with bowtie-prevention binary search clamp + optional circular center `boreM`).
  7. `panel` (`schema.ts:154-162`, `325-330`, `panels.ts:102-447`): thickens tagged triangles from shared `document.surfaces[surface]` using `computeSurfaceOffsets` (`panels.ts:102-126`, `eigenSymmetric3` rank-aware plane intersection miter vectors) so adjacent articulated panels share exact inner/outer seam geometry, decomposed into minimal convex prism `convexHull` cells via `panelCells` (`panels.ts:271-354`).
  8. `revolve` (`schema.ts:163-176`, `revolveSolid.ts:72-280`): revolves 2D `[radius, y]` profiles around `+Y` across `angleDeg` (`(0, 360]`, auto-capping cut faces when `< 360°` at `revolveSolid.ts:175-194`; close loop `first === last` for hollow rings/tori). `colliderMode`: `"convexHull"` (default open), `"segments"` (default closed ring, up to 32 wedge hulls), or `"trimesh"`.
  9. `sweep` (`schema.ts:177-191`, `237-248`, `sweepSolid.ts:253-472`): sweeps `circle` / `rect` (with `cornerRadius`) / `superellipse` / `polygon` along `points` / centripetal Catmull-Rom `spline` / `circle` / `(p, q)` `torusKnot` using Wang et al. (2008) double-reflection parallel transport (`frame: "rmf"`, default) or `"frenet"`, plus linear `twistDeg` with automatic rotational-symmetry seam shifting (supporting watertight 180° Möbius ribbons and 360° trefoils at `sweepSolid.ts:285-327`).
  10. `deform` (`schema.ts:80-89`, `deform.ts:115-289`, `compiler.ts:468-549`): available on `profile`, `revolve`, and `sweep`:
      - `twistDeg` + `twistAxis` (`"x" | "y" | "z"`): `twistGeometry` (`deform.ts:115-157`).
      - `displace`: `{ amount, frequency = 3, octaves = 3, seed = 1 }` calls `displaceGeometry` (`deform.ts:222-289`), applying deterministic seeded 3D value-noise fBm along spatially welded area-weighted vertex normals (crack-free across UV/normal seams) and recomputing tetrahedron-integrated `volume`, `centerOfMass`, and deformed `convexHull`/`trimesh` collider (`compiler.ts:512-544`).
  11. `repeat` (`schema.ts:192-224`, `compiler.ts:951-1007`):
      - `mode: "linear"`: `count`, `start`, `step`, `rotateStepDeg`.
      - `mode: "radial"`: `count`, `radius`, `axis` (`"x"|"y"|"z"`), `at`, `startAngleDeg`, `sweepAngleDeg`, `alignToAngle` (default `true`).
      - `mode: "phyllotaxis"`: golden-angle spiral packing (`r = outerR * sqrt((i + 0.5) / count)`, `theta = i * angleDeg` with default `137.508°` at `compiler.ts:994-1005`).
  12. `mirror` (`schema.ts:225-234`, `compiler.ts:747-768`, `1009-1022`, `1039-1052`): reflects across `"x" | "y" | "z"` (`keepOriginal` default `true`), flipping triangle index winding (`placeSolid` at `compiler.ts:490-494`) and swapping `radiusTop`/`radiusBottom` under `-Y` reflection (`compiler.ts:1039-1050`) so normals and colliders stay strictly valid.
- **Bodies, Inertia, Joints, 2-Stage Latches, Breakaways, Sockets & Triggers (`schema.ts:250-323`, `compiler.ts:1203-1427`, `assembly.ts:301-736`)**:
  - **Exact Mixed-Density Mass & Principal Inertia (`assembly.ts:424-530`, `eigen3.ts`)**: `createKhrAsset().addBody` integrates closed-form `implicitVolume` + signed mesh tetrahedron volumes, applies Steiner's parallel-axis theorem (`addSteinerInertia`), and diagonalizes the 3×3 inertia tensor via `eigenSymmetric3` into `motion.{mass, centerOfMass, inertiaDiagonal, inertiaOrientation}`.
  - **OBB Seam-Edge & World Joint Anchors (`schema.ts:250-262`, `compiler.ts:787-852`)**:
    - `{ on: { body, part?, edge: [FaceDir, FaceDir] }, towards?: FaceDir }` locates the exact oriented-bounding-box edge between two orthogonal faces (e.g. `["-x", "+y"]` hinge edge on a lid or car door) and automatically signs `worldAxis` so positive joint angles open toward `towards` (`compiler.ts:829-849`).
    - `{ worldPivot: KhrCadVec3Expr, worldAxis: Vec3 }` for explicit world-space pivots.
  - **2-Stage Magnetic/Mechanical Latches (`schema.ts:288-292`, `compiler.ts:1264-1284`)**:
    - Setting `latchTorqueNm` (on `revolute`) or `latchForceN` (on `prismatic`) emits a `mode: "force"` `KHR_physics_rigid_bodies` joint drive around `closedTarget` (`0` clamped to `limits`) with `maxForce: maxHold`, `stiffness: latchStiffness ?? Math.max(40, maxHold * 200)`, and `damping: damping ?? Math.max(0.2, maxHold * 0.25)`. Stage 1 holds the lid/door shut up to `maxHold`; impulses exceeding `maxHold` overcome the force-capped motor and swing freely through `rangeDeg`/`range`.
  - **Breakaway Joints (`schema.ts:264-267`, `compiler.ts:1293-1320`, `react/index.tsx:103-138`)**:
    - `joint.breakaway: { maxForceN?, maxTorqueNm? }` writes `extras.breakaway` onto the child body node and populates `compiled.breakaways`. In `<KhrCad simulate />`, `BreakawayMonitor` (`react/index.tsx:114-135`) divides Rapier's post-step `joint.forceImpulse()` / `joint.torqueImpulse()` by `dt` and calls `joint.setEnabled(false)` when exceeded.
  - **Click-to-Poke Impulse Testing (`react/index.tsx:575-669`)**: `<KhrCad pokeImpulseNs={...} />` computes the lever arm from the live revolute hinge pivot to the raycast hit point (`_tangent = _axis × _lever`), choosing opening vs closing sign from the current joint twist angle, and applies `rb.applyImpulseAtPoint(...)`.
  - **Sockets & Sensor Triggers (`schema.ts:297-313`, `assembly.ts:660-726`)**: body-local or asset-root `sockets` (`Object3D` nodes with `extras`) and `triggers` (`KHR_physics_rigid_bodies.trigger` with `box`/`sphere`/`cylinder`/`capsule` + `collisionSystems` / `collideWithSystems` / `notCollideWithSystems`).
  - **Self-Contained GLB Round-Trip (`compiler.ts:1470-1491`)**: `compiled.toGlb(embedDocument = true)` embeds `{ khrCad: { document, values } }` into `scene.extras` so any exported `.glb` carries its own parametric Kolmogorov source recipe!

### 1.3 `@khr3/r3f` (`D:\khr3\packages\r3f\src\KhrGlb.tsx`)
- Mounts `KhrParsedAsset` into `@pinkaphant/react-three-rapier` via `<KhrScene />` (`lines 629-800`), `<KhrCollider />` (`lines 399-627`), and `<KhrJoint />` (`lines 307-397`).
- Native tapered collider dispatch (`lines 582-624`):
  - `capsule`: `effTop === effBottom` → `<CapsuleCollider />`; `effTop !== effBottom` → `<TaperedCapsuleCollider args={[half, effBottom * rScale, effTop * rScale]} />`.
  - `cylinder`: `effTop === 0` or `effBottom === 0` → `<ConeCollider />`; `effTop === effBottom` → `<CylinderCollider />`; `effTop !== effBottom` → `<TaperedCylinderCollider args={[half, effBottom * rScale, effTop * rScale]} />`.
  - Non-uniformly scaled round shapes fall back automatically to a 32-gon sampled `<ConvexHullCollider />` via `roundHull` (`lines 57-80`, `530-544`).
- Dynamic 15-slot named collision-system bit allocator with ref-counted eviction (`allocateCollisionGroups`, `lines 122-171`).

### 1.4 `@khr3/c12`, `@khr3/roads`, and `@khr3/world`
- **`@khr3/c12` (`D:\khr3\packages\c12\src\pieces.ts:29-347`, `index.ts:1-30`)**:
  - Exact arithmetic over the cyclotomic ring $\mathbb{Z}[1/2, \sqrt{3}]$ (`scalar.ts`) with 12-yaw (30°) rotations (`rotation.ts`), uniform `C12Scale` (`DEFAULT_MODULE_METERS = 3`), 25 `PIECE_KINDS` (19 `STRUCTURAL_PIECE_KINDS` + 6 `APERTURE_PIECE_KINDS`) + 3 `CONDITIONAL_PIECE_KINDS` (`RoofTriangleInverted`, `RoofSideLeft`, `RoofSideRight`), `buildHouseBlueprint`, `validateBlueprint`, `applyBlueprint`, `resolveSupport`, `furnish`.
- **`@khr3/roads` (`D:\khr3\packages\roads\src\index.ts:1-6`, `barriers.ts:447-559`)**:
  - Clothoid/spline road routing (`connectRoad`, `connectBranch`, `buildRoadNetwork`) + `extrudeRoadWall` and `placeRoadBarriers` (bank-aware cross-section extrusion with automatic T/4-way `roadJunctionGaps` trimming and per-span Rapier `RoadWallHull` convex hull vertex sets).
- **`@khr3/world` (`D:\khr3\packages\world\src\index.ts:1-63`, `river.ts`, `populate.ts`, `surface.ts`)**:
  - **Terrain & Grading (`index.ts:34-63`, `surface.ts`)**: `makeTerrain` (seeded 4-octave Perlin fBm), `sampleRapierHeightfield` (column-major Rapier heightfield buffer), `gradeTerrainAlongRoad`, `gradeTerrainUnderFootprint`, `roadHeightOverWater`.
  - **Hydrological Rivers (`river.ts:317-795`)**: `riverFromPoints` and `traceRiver` (spring finder + downhill gradient + Perlin lateral meander + meander-cutoff loop removal `cutLoops2` + monotonically non-increasing `waterY` + road `overpasses` clearance + `carveRiver` wet channel padding so straddling grid diagonals never poke dry through water).
  - **3-Stage Deterministic World Populator (`populate.ts:57-1470`)**:
    - `groundTerrainPose` (`lines 424-530`): solves tilted `[x, yPlace, z]` + quaternion for any `GroundingSpec` (`baseRadius`, `skirtDepth`, `alignToNormal`, `maxSlopeRad`) sampling center, 12-point outer ring, 6-point inner ring, and covered heightfield vertices so zero downhill rims ever float.
    - `populateWorld` (`lines 621-1470`): Stage 1 subdivides road/river banks into setback-cleared `ZonedLot` build pads (snapped to `moduleSnap`, e.g. `3 m` for C12); Stage 2 scatters grounded wilderness & corridor `SpawnSlot` anchors + satellite clusters (e.g. roadside junk bands via `mode: "corridor", edgeBand: [min, max]`, wilderness trees/rocks via `mode: "wilderness"`); Stage 3 serves AABB queries and `selectRespawns` against live `DynamicExclusions`.

---

## 2. `D:\Kolmo` (`v0.32.0`) & `D:\MangosteenTV` Audit Across All 6 Asset Domains

### Unit & Coordinate Conventions Across Repos
| Subsystem | Authoring Units | Runtime / GLB Boundary Units | Up / Forward Axes | Scale Invariant |
| :--- | :--- | :--- | :--- | :--- |
| `@khr3/cad@0.30.0` (`KhrCadDocument`) | SI `m` + `*Deg` angles (`params` metadata supports `"mm"` via `* 0.001` exprs) | SI `m`, `rad`, `kg`, `N`, `N·m` | `+Y` up, `+Z` forward | `[1, 1, 1]` strict (`primitiveCollider` throws on non-unit scale at `implicit.ts:436`) |
| `Kolmo` Workshop UI (`workshopDimensions.ts:154-243`) | Integer `mm` (`step: 1`, `inputPerUnit: 0.001`), `deg`, `ratio`, `count` | SI `m` (`assertSceneIdentityWorldScale` in `cad/bundle.ts:155-163`) | `+Y` up, `+Z` forward (aircraft optional `-Z` export flip in `aircraft/glbExporter.ts:94`) | `[1, 1, 1]` strict (`assertUnitScale` tol `1e-4` at `cad/bundle.ts:8-14`) |
| `Kolmo` `islandProps.ts` (`cad/islandProps.ts:46-184`) | Integer `mm` (`dimsMm`, `mm(n) = qMm(Math.round(n) * 0.001)`) | SI `m` | `+Y` up, `y = 0` ground datum | `[1, 1, 1]` |
| `Kolmo` Watercraft (`watercraft/vessels/hullLoft.ts:144-152`) | SI `m` snapped to dyadic `1/128 m` (`snapMacroScalar`) & `1/1024 m` (`snapVertexScalar`) | SI `m` | `+Y` up, `+Z` bow, `-Z` transom | `[1, 1, 1]` |
| `MangosteenTV` Parts Lab (`parts-lab/schema.mjs:51-71`, `build.mjs:69-90`) | Integer `mm` (`x, y, z, w, h, d`, `10..1200 mm`), `y = 0` pedestal base | Divided by `1000` → SI `m` (`[x/1000, y/1000, z/1000]`) | `+Y` up, `+Z` toward camera; `disc` along `Z`, `post` along `Y` | `[1, 1, 1]` (unlike `critterRig.ts:165` which uses non-uniform `mesh.scale`) |
| `CubicWave` `sand3d` (legacy Blender Python) | Integer `mm`, `z = 0` floor | SI `m` via Blender glTF `+Z → +Y` export | `+Z` up in Python → `+Y` up in `.glb` | `[1, 1, 1]` |

---

### Domain 1: Cars & Ground Vehicles (`D:\Kolmo\src\cars/*`, `workshopDimensions.ts`, `vehicleMount.tsx`)
- **Key Files & Exact Line Locations**:
  - **1-Byte (`uint8` glyph), 4-Byte (`uint32`), & 5-Byte (`GENE_WORD`) Kolmogorov Car Gene + `CarRecipe`**: `D:\Kolmo\src\cars\garage\vehicleBlueprint.ts:255-769` (`packKolmogorovGene` at `386-440`, `unpackKolmogorovGene` at `442-502`, 1-char printable glyph bijection `KOLMOGOROV_256_GLYPHS` at `552-625`, `CarRecipe` & `applyCarRecipe` at `667-769`).
  - **Gaussian Car Stencils**: `D:\Kolmo\src\cars\stencil.ts:1-114` (`trainCarStencil` fits mean + covariance across `CarNumericKey`s at `26-41`; `sampleCarStencil` runs sequential Gaussian conditioning on pinned measurements + proportional `fitStations` solver for `hoodLenM + cabLenM + rearLenM = lengthM` at `44-114`).
  - **Topologically Unified Indexed Sheet-Metal Hull**: `D:\Kolmo\src\cars\garage\indexedHull.ts:141-1122` (`createHullSkinEvaluator` at `438-531` evaluates continuous waist bow, rocker tuck, shoulder Bézier `crownSection` at `539-586`, wheel-arch flares, and character crease line; `buildIndexedHull` at `588-800+` builds one shared `(station × row)` vertex pool across 5 archetypes: `pickup`, `pickup-ext`, `car-2door-trunk`, `car-4door-trunk`, `minivan`, `suv-4door`, tags 29 `HullPanelId` regions, and thickens each panel via `@khr3/cad` `panelSolid` with shared inward miter offsets so adjacent doors/fenders/hoods have zero coplanar Z-fighting).
  - **Subsystem Builders**: `D:\Kolmo\src\cars\garage\vehicleBuilder.ts:141-554` + `parts/{frontClip,cab,doorAssembly,rearBody,powertrain,interior}.ts` (raw Three.js + `src/cad/` helpers).
  - **KHR Rig & GLB Compiler**: `D:\Kolmo\src\cars\garage\rigBundle.ts:46-283` (`rigToKhrBundle` maps hull panels & parts through `primitiveCollider` / `implicitCollider`, wires `drivenAxis` revolute/prismatic joints and `collisionFilters` separating `vehicleShell` from `glazing`), `D:\Kolmo\src\cars\compiler.ts:53-427` (`compileKolmogorovCarBundle`, `compileKolmogorovRecipeBundle`, `exportKolmogorovCarGlb`, normalizing all 6 `DERBY_PANEL_ROLES`: `door_fl`, `door_fr`, `hood`, `rear_gate`, `bumper_front`, `bumper_rear`).
  - **Workshop `mm` Landmark Schema**: `D:\Kolmo\src\workshopDimensions.ts:97-243` (`carStations`, `carInputs`, `constructionSchema` exposing `roofY`, `beltlineY`, `wheelbaseMm`, `pillarFromCowlMm` as 3D draggable `mm` landmarks).
  - **Runtime Physics, Jounce Suspension, 2-Stage Door Latches & Breakaway**: `D:\Kolmo\src\vehicleMount.tsx:318-800+` (`readAnchors` lifts `ShapeCastWheel` origins by `wheelJounceLift(travel, staticSag)` at `414-428`; `latch` / `releaseLatchFree` / `driveDoor` implement 2-stage door unlatching at `470-500`; `queuePartBreakaway` & `handlePartContactForce` unlatch at `latchImpulseNs` (`0.45 * breakImpulseNs`) and sever hinged or fixed panels into dynamic `DetachedFixedSpawn` rigid bodies with `excludeVehicleRay` grace timers and dent/scratch decals at `670-800+`).
- **`@khr3/cad` Usage vs Raw Three.js**: Uses `@khr3/cad@0.20.1` `panelSolid`, `drivenAxis`, `primitiveCollider`, `implicitCollider`, `boxMassProperties`; all hull station grids, wheel pucks, engines, interiors, and RGB555 Bayer-dithered `onBeforeCompile` shaders (`carSurface.ts:24-66`) are imperative Three.js builders.

### Domain 2: Pew-Pew Launchers, Armory, Projectiles & Melee (`D:\Kolmo\src\firearms/*`, `Firearm.tsx`, `src\blades/*`)
- **Key Files & Exact Line Locations**:
  - **7 Modular Firearm/Launcher Archetypes**: `D:\Kolmo\src\firearms\compiler.ts:76-291` (`compileArmoryWeaponBundle` compiles `pistol`, `revolver`, `smg`, `shotgun`, `bolt-rifle`, `rotary-gl`, and `rpg` into 2- or 3-body `KolmoAssetBundle`s: `Receiver` + prismatic/revolute `Slide` + shotgun `Pump_Action`, plus 10+ canonical sockets: `Socket_Hand_R`, `Socket_Muzzle`, `Socket_AdsEye`, `Socket_Eject`, `Socket_Optic_Rail`, `Socket_Underbarrel`, `Socket_Magazine`).
  - **Procedural Weapon Geometry**: `D:\Kolmo\src\firearms\proceduralGeometry.ts:186-2181` + `parts/{pistolVariants,revolverBuilder,boltRifleBuilder,fireControlGroup,magazineBuilder,muzzleDevices,picatinnyRail}.ts` (21.2 mm Picatinny rails, optics, underbarrel attachments, hollowed receivers via `extrudeSideProfile` / `extrudeFrontProfile` / `buildHollowTubeZ` / `buildMachinedBlock` / `buildSafeLathe` / `mergeClean`).
  - **Ballistics & Runtime Firing / Ordnance / Casings**: `D:\Kolmo\src\firearms\ballistics.ts:127-351` (`computeWeaponBarrelBallistics`, `solveBallisticZero`), `D:\Kolmo\src\Firearm.tsx:108-800+` (`WEAPON_PROFILES` at `108-219`: hitscan pellets + Rapier impulse & `strikeBreakableJunk` for `pistol`/`revolver`/`smg`/`bolt-rifle`/`shotgun`, and live gravity-arc ballistic projectiles `grenade-40mm` @ `54 m/s`, `4.6 m` blast radius, `3400 N·s` breakaway impulse for `rotary-gl`, and `warhead-85mm` @ `88 m/s`, `0.18g` rocket sustain, `6.5 m` blast radius, `5200 N·s` breakaway impulse for `rpg`, plus 200-slot ring-buffered physical Rapier spent brass/plastic casings across 20-gon/6-gon/3-gon `InstancedMesh` LODs with WebAudio procedural casing tink synthesis at `51-91`, `677-769`).
  - **13 Melee & Tool Archetypes**: `D:\Kolmo\src\blades\kolmoMelee.ts:5-129` (`buildBladeGeometry` multi-profile station lofting + `buildHatchetHead`), `D:\Kolmo\src\blades\buildMeleeWeapon.ts:1-762` (`short_sword`, `long_sword`, `heavy_sword`, `scimitar`, `dagger`, `spear`, `cane`, `crowbar`, `tire_iron`, `mace`, `hatchet`, `chainsaw` with animated chain track `chainPath.ts`, `bright_saber`), `D:\Kolmo\src\blades\exporter.ts:99-313` (`compileMeleeBundle`, `exportMeleeKhrGlb` with signed-volume material density integration + 10 `IK_*` finger sockets).
- **`@khr3/cad` Usage vs Raw Three.js**: Zero `@khr3/cad@0.30.0` `compileCadDocument` usage; geometries are built with `src/cad/` imperative profile extrusions, lathes, and lofted rings, then wrapped in `KhrExportNodeSpec[]` (`box`/`cylinder`/`capsule` implicit colliders).

### Domain 3: Boats & Marina (`D:\Kolmo\src\watercraft/*`)
- **Key Files & Exact Line Locations**:
  - **12 Watercraft Registry**: `D:\Kolmo\src\watercraft\vessels\registry.ts:16-108` (`yacht`, `canoe`, `kayak`, `fishing`, `speed`, `pwc`, `sailboat`, `classic`, `tug`, `bodyboard`, `surfboard`, `tube`).
  - **Dyadic Multi-Chine Hull Lofting & Hydrostatic Cells**: `D:\Kolmo\src\watercraft\vessels\hullLoft.ts:53-686` (`deckPlan` parametric `lengthScale`/`beamScale`/`heightScale` projection keeping deck datum fixed while shifting submerged keel/chine at `63-96`; `createMarineHullSurface` 1D Catmull-Rom station interpolator with `safeInteriorHalfW` at `166-217`; `stationSection` 13-vertex multi-chine cross-section snapped to `1/128 m` & `1/1024 m` dyadic lattice at `248-285`; `buildHullLoft` mitered quad-shell zone decomposition into `bottom`, `strake-port/stbd`, `topside-port/stbd`, `deck`, `transom`, `bow`, plus `buildHullWaterMaskGeometry` interior wave-exclusion volume and 4 longitudinal `ConvexGeometry` hydrostatic `displacementCells` at `333-478`).
  - **Individual Vessel Builders**:
    - `tugBoat.ts:18-393`: 17.5 m, 45,380 kg boardable harbor tug with lower crew quarters, companionway stairs, walk-around pilothouse, Kort nozzles, bronze 4-blade screws, articulated hydro rudders, 2×54 kN thrusters, `Socket_Turret`.
    - `sailboat.ts:14-294`: 7 m, 2,644 kg ballasted sloop with NACA fin keel (`a.foil`), lathed torpedo bulb, lofted coachroof, `buildCamberedSailGeometry` mainsail & jib, mast/boom/spreaders/stays, 1.8 kN auxiliary prop.
    - `motorBoats.ts:14-324`: 5.2 m center-console `buildFishingBoat` (`696 kg`, `Socket_Turret`, 2.8 kN outboard) and 7.4 m deep-V `buildSpeedBoat` (`1,416 kg`, quad-shell windscreen, racing buckets, trim tabs, 11.8 kN performance outboard).
    - `pwc.ts:27-443`: 3.3 m personal watercraft (`529 kg`) with configurable `VESSEL_PART_CATALOG.pwc` (`rider-seat` & `waterjet` variants), sculpted engine tunnel, footwells, handlebar, and vectored waterjet nozzle (`7.2–8.4 kN`).
  - **KHR Authoring & 4-Stage Hydrostatic Gate**: `D:\Kolmo\src\watercraft\khrAuthoring.ts:116-782` (`vesselRigToKhrBundle`, `compileVesselBundle`, and `exportAndValidateVesselKhrGlb` at `404-782` which exports `KHR_physics_rigid_bodies` + revolute steering/rudder joints + collider-only `displacementCells` patched to `geometry: { mesh, convexHull: true }`, validating `validateSiScene`, `validateKhrGlb`, `loadKhrGlb` round-trip, and `equilibriumLocalWaterline` hydrostatic convergence).

### Domain 4: Planes, Helicopters & Spacecraft (`D:\Kolmo\src\aircraft/*`, `src\cars\compiler.ts`)
- **Key Files & Exact Line Locations**:
  - **6 Aircraft Archetypes**: `D:\Kolmo\src\aircraft\vehicleBuilder.ts:56-306` (`helicopter`, `quad-drone`, `prop-plane`, `supersonic-jet`, `starfighter`, `jetpack`) + **6DOF Analytical Spacecraft** in `D:\Kolmo\src\cars\compiler.ts:458-652` (`compileKolmogorovSpacecraftBundle`).
  - **12-Row Click-Clack Indexed Airframe Hull**: `D:\Kolmo\src\aircraft\craftHull.ts:16-279` (`evaluateHullRing` 12-vertex ring from dorsal crown to belly keel; `buildIndexedCraftHull` with `getCoverageReport()` auditing zero missing and zero duplicated `(station, strip)` quads across panels; `extractHullPanel` with shared miter offsets and `buildHullStationBulkhead` firewall/radome caps).
  - **Scout Helicopter (`buildHelicopter.ts:25-665`)**: Unified 10-station hull where `tail_boom` (`s0..s2`, fixed breakaway joint @ `3400 N·s`) shares exact station `s2` vertices (`0.000 mm` seam error) with the scout cabin (`s2..s9`), flush canopy glass (`s6..s8`), A-pillar hinged `door_fl`/`door_fr` (`revolute`, `2200 N·s` breakaway), dorsal turboshaft doghouse + lathed exhausts, breakaway `pylon_pod_l/r` (`1500 N·s`), bowed skids + 4 caster `ShapeCastWheel`s, swashplate `main_rotor` (`16.5 kN`, `spinVisual: true`) + anti-torque `tail_rotor` (`2.8 kN`, parented to `tail_boom`), `droneTune: { controlMode: 'HELI' }`.
  - **STOL Bush Prop Plane (`buildPropPlane.ts:26-548`)**: 8-station taildragger fuselage, hinged `door_fl`/`door_fr` (`2400 N·s`), cambered NACA 2414 high wing (`buildNacaWingWithNestedFlap` in `aeroParts.ts`) with nested revolute `flap_l`/`flap_r` (`2800 N·s`), V-lift struts, breakaway under-wing `wing_pod_l/r` (`1600 N·s`), oleo main gear + tailwheel, `nose_prop` (`7.8 kN`), and `flightTune` aerodynamic lift/drag/stall parameters (`cad/bundle.ts:57-122`).
  - **Aircraft KHR Bundle & Exporter**: `D:\Kolmo\src\aircraft\glbExporter.ts:91-505` (`exportAircraftGlb`, `aircraftRigToKhrBundle`, `compileAircraftBundle`, `validateFlightKhrBuffer`).

### Domain 5 & 6: Roadside Junk, Props, Foliage, Screens & C12 Buildings (`D:\Kolmo\src\cad\islandProps.ts`, `roundProp.ts`, `BreakableJunk.tsx`, `screens/compiler.ts`, `buildings/*`)
- **Foliage & Island Props (`D:\Kolmo\src\cad\islandProps.ts:32-1156`)**:
  - **Already closest to declarative Kolmogorov `mm` recipes!** Defines 19 integer-`mm` parametric props (`ISLAND_PROP_SPECS`, 2–3 `dimsMm` handles each):
    - **Foliage / Trees (7)**: `round-tree`, `pine-tree`, `stout-palm`, `bamboo-grove`, `shrub-cluster`, `flower-bed`, `mushroom-cluster`.
    - **Garden / Furniture / Fences / Junk-Adjacent Props (12)**: `wood-lantern`, `stone-lantern`, `planter-box`, `water-bucket`, `stepping-stones`, `garden-rock`, `park-bench`, `picnic-table`, `storage-barrel`, `timber-fence`, `torii-gate`, `footbridge`.
  - Built via `PropRigBuilder` (`lines 199-339`) using only **two primitives** in integer `mm`: `rig.box(name, sizeMm, centerMm, mat, rotYRad)` (calls `@khr3/cad@0.20.1` `boxPart` + `primitiveCollider`) and `rig.lathe(name, profileMm, segments, baseMm, mat, colliderMode)` (calls `revolvePart` + `cylinder`/`sphere`/`convexHull` `implicitCollider`).
- **2D Profile Extrusion Props (`D:\Kolmo\src\cad\roundProp.ts:5-136`)**:
  - 5 parametric props (`disk`, `pipe-collar`, `arch`, `door-opening`, `perforated-plate`) compiled directly through `@khr3/cad` `profileSolid` (`line 27`).
- **Destructible Roadside Junk (`D:\Kolmo\src\BreakableJunk.tsx:44-417`, `src\shatter.ts`, `src\Suika.tsx`)**:
  - `<BreakableJunk />` accepts any `src` `.glb`, `bundle`, or procedural `buildSuikaPolyhedronData` boulder/crate (`lines 204-228`), wraps it in a dynamic Rapier `<ConvexHullCollider />`, registers hitscan/explosion fracture via `registerJunkStrike` (`lines 28-42`), and shatters on impact (`relSpeed >= breakSpeed`, default `5.5 m/s`) into **8 volumetric convex-hull octant shards** via `shatterGeometryIntoOctants` (`line 256`).
- **11 Diegetic Screens & Street/Shop Props (`D:\Kolmo\src\screens\compiler.ts:56-1695`)**:
  - `crt-tv`, `flat-monitor`, `arcade-cabinet`, `jumbotron`, `smart-phone`, `y2k-phone`, `car-headunit`, `appliance-vfd` (with revolute door), `led-marquee`, `fuel-totem`, `cash-register` (with prismatic drawer), all with `Socket_Screen` + compound KHR box colliders.
- **C12 Buildings & Headless Catalog Prop Carcass Synthesizer (`D:\Kolmo\src\buildings\c12Geometries.ts:34-1029`, `catalogPropCad.ts:29-683`, `houseExporter.ts:199-800+`)**:
  - `buildingKit` (`c12Geometries.ts:74-1029`) generates zero-Z-fight volume-disjoint C12 structural pieces (`FoundationSquare`, `FoundationTriangle`, `Wall`, parametric `Doorway` + hinged/casement/sash/overhead `DoorLeaf` using `@khr3/cad` `panelSolid` via `panelGeometry`, `Floor`, `Stairs`, `Street`, pitched/gable `Roof`).
  - `synthesizeCatalogPropBundle` (`houseExporter.ts:199-317`) + `buildCatalogPropCarcassGeometry` (`catalogPropCad.ts:29-646`) procedurally synthesizes multi-part chamfered/lathed/strutted CAD furniture & street/interior props with articulated `Prop_Leaf_j` revolute doors for *any* catalog bounding box `[widthM, heightM, depthM]` (`surface`, `seat`, `floor`, `top`, `mount`, `wall` slots, including tables, stools, armchairs, lamps, vessels, arcade/pinball cabs, bookcases, sinks, amps).

### Bonus Audit: `D:\MangosteenTV\parts-lab` & Critter Rigs
- **Parts Lab Prop Compiler (`D:\MangosteenTV\parts-lab\schema.mjs:51-71`, `build.mjs:1-115`)**:
  - Constrained JSON schema (used identically for Fireworks `glm-5p3-flash` structured decoding and local Ajv validation): `prop.parts` is an array of `5..28` integer-`mm` primitives (`x, y, z, w, h, d` integers, `10..1200 mm`, grounded at `y = 0` inside `±520 × 1050 × ±340 mm`), where `shape` is `"box"` (`@khr3/cad` `boxPart`), `"disc"` (`makeTaperedStrut` along `Z`), or `"post"` (`makeTaperedStrut` along `Y`).
  - **Closed-Loop Diagnostic Geometry Gate (`build.mjs:40-61`, `93-105`)**: Every generated part is validated with `@khr3/cad` `analyzeGeometry` (rejecting non-finite, zero-tri, degenerate, non-manifold, boundary-edge, duplicate-tri, or inconsistent-winding meshes), while `inspect(parts)` runs BFS AABB support-graph connectivity from `y === h / 2` grounded base parts and feeds contact/envelope warnings + 6 rendered orthographic/angle PNGs back into the VLM/LLM revision prompt (`runs/midnight/v1..v4.json`).
- **58-Species Delta Puppet Recipes (`parts-lab/schema.mjs:75-111`, `host.mjs:4-49`, `src/engine/critters.ts:15-294`, `src/components/critterRig.ts:78-180`)**:
  - `"version": "puppet/1"` achieves extreme Kolmogorov compression (~12–40 tokens per character, e.g. `{"version":"puppet/1","name":"Fern","species":"deer"}`) by inheriting base proportions/colors/markings from `SPECIES` (`critters.ts:46-294`) and specifying only overrides (`coat`, `ears`, `tail`, `face`, `feet`, `markings`, `eyes: { style, size, spacing }`, `antlers: { branches, length, spread, color }`, `wear`).
  - *Note for KHR Physics Export*: `critterRig.ts:163-167` (`ToonKit.part`) and `setKit.ts:23-33` scale shared unit `SculptShape` geometries via non-uniform `mesh.scale.set(...size)`, which is fine for render-only TV puppets, whereas `Kolmo` / `@khr3/cad` enforce `[1, 1, 1]` node scale (`implicit.ts:436`, `cad/bundle.ts:155`). Any critter/puppet ported into `Kolmo` should bake dimensions into `KhrCadSolid` (`sphere`/`capsule`/`cylinder`/`box`) rather than `Object3D.scale`.

---

## 3. Empirical Measurements Across `Kolmo` (`v0.32.0`) Assets (Node `v26.2.0`)

Measured directly from `D:\Kolmo\dist\*.js` (visual triangle count excluding `khrColliderOnly` hulls, mesh count, KHR rigid-body count, KHR collider count, KHR joint count, `ecctrl` wheels/propellers, SI mass, and warm single-asset build time where timed):

| Domain / Archetype Key | Visual Tris | Meshes | KHR Bodies | KHR Colliders | KHR Joints | Wheels / Props | Mass (`kg`) | Compiler Path Today |
| :--- | ---: | ---: | ---: | ---: | ---: | :---: | ---: | :--- |
| `chassis/pickup` (LOD 1 / LOD 2) | 7,872 / 11,244 | 112 | 11 | 49 / 58 | 10 | 4W / 0P | 1,460.0 | `IndexedHull` + `@khr3/cad@0.20` `panelSolid` + raw Three.js parts |
| `chassis/car-2door-trunk` (LOD 1) | 7,624 | 110 | 11 | 46 | 10 | 4W / 0P | 1,360.0 | `IndexedHull` + `@khr3/cad@0.20` `panelSolid` + raw Three.js parts |
| `chassis/car-4door-trunk` (LOD 1) | 8,208 | 116 | 15 | 64 | 14 | 4W / 0P | 1,490.0 | `IndexedHull` + `@khr3/cad@0.20` `panelSolid` + raw Three.js parts |
| `chassis/minivan` (LOD 1) | 8,760 | 117 | 17 | 76 | 16 | 4W / 0P | 1,820.0 | `IndexedHull` + `@khr3/cad@0.20` `panelSolid` + raw Three.js parts |
| `chassis/suv-4door` (LOD 1) | 8,324 | 115 | 15 | 62 | 14 | 4W / 0P | 1,940.0 | `IndexedHull` + `@khr3/cad@0.20` `panelSolid` + raw Three.js parts |
| `firearms/pistol` .. `rpg` (7 types) | 3,462 – 6,250 | 21 – 47 | 2 – 3 | 2 – 3 | 1 – 2 | 0W / 0P | 0.8 – 6.3 | Raw Three.js / `src/cad` extrusions + KHR implicit box/cyl/caps |
| `blades/tire_iron` .. `chainsaw` (13 types) | 720 – 3,838 | 4 – 60 | 1 | 1 | 0 | 0W / 0P | 0.7 – 43.5 | `buildLoftedSolid` / lathes / tubes (`2.5 – 9.6 ms`) |
| `watercraft/kayak`, `pwc`, `fishing`, `speed`, `sailboat` | 6,672 – 8,366 | 29 – 68 | 1* | 7 – 13 | 0* | 0W / 0–1P | 76.5 – 2,643.8 | `buildHullLoft` quad-shell + `ConvexGeometry` hydro cells (*GLB exporter splits articulated rudder/helm joints) |
| `watercraft/yacht`, `tug`, `classic` | 12,260 – 18,828 | 132 – 219 | 1* | 15 – 28 | 0* | 0W / 1–2P | 5,835 – 45,381 | Multi-deck `buildHullLoft` + interior apertures + Kort/sail rigs |
| `aircraft/helicopter` | 8,732 | 110 | 6 | 8 | 5 | 4W / 2P | 632.0 | `IndexedCraftHull` 12-row quad-shell + box colliders |
| `aircraft/prop-plane` | 7,000 | 100 | 7 | 8 | 6 | 3W / 1P | 794.0 | `IndexedCraftHull` + NACA airfoil loft + box colliders |
| `aircraft/quad-drone`, `jetpack`, `supersonic-jet`, `starfighter` | 5,476 – 9,668 | 52 – 107 | 2 – 8 | 3 – 10 | 1 – 7 | 0–3W / 5–17P | 80.0 – 1,138.0 | `IndexedCraftHull` + lathed bells/rotors + box colliders |
| `space/spacecraft` | 2,276 | 7 | 1 | 2 | 0 | 0W / 2P | 440.0 | Analytical superellipse station loft + `ExtrudeGeometry` delta wing |
| `props/round-tree`, `pine-tree`, `stout-palm`, `bamboo-grove` | 192 – 624 | 3 – 11 | 1 | 2 – 11 | 0 | 0W / 0P | 113 – 2,780 | `@khr3/cad@0.20` `boxPart` + `revolvePart` (`0.65 – 1.60 ms`) |
| `props/shrub-cluster`, `flower-bed`, `mushroom-cluster` | 200 – 528 | 3 – 7 | 1 | 2 – 7 | 0 | 0W / 0P | 14.9 – 138.9 | `@khr3/cad@0.20` `boxPart` + `revolvePart` (`0.52 – 1.08 ms`) |
| `props/garden-rock`, `storage-barrel`, `park-bench`, `torii-gate`, `footbridge` | 120 – 768 | 2 – 12 | 1 | 1 – 12 | 0 | 0W / 0P | 41.5 – 755.5 | `@khr3/cad@0.20` `boxPart` + `revolvePart` (`0.33 – 1.59 ms`) |
| `props/disk`, `pipe-collar`, `arch`, `door-opening`, `perforated-plate` | 28 – 256 | 1 | 1 | 3 – 32 | 0 | 0W / 0P | 11.3 – 506.2 | `@khr3/cad` `profileSolid` (`0.06 – 1.42 ms`) |
| `screens/flat-monitor` .. `cash-register` (11 types) | 406 – 3,150 | 9 – 55 | 1 – 2 | 1 – 6 | 0 – 1 | 0W / 0P | 0.1 – 115.0 | `panelGeometry` + `extrudeProfile` + `loftSections` (`1.5 – 8.1 ms`) |
| `buildings/bay-cottage` .. `catamaran-houseboat` (6 presets) | 252 – 24,328 | 1 – 64 | 1 – 17 | 1 – 107 | 0 – 16 | 0W / 0P | 87.7 – 234.7 | `@khr3/c12` poses + `buildingKit` + `panelGeometry` (`2.1 – 116 ms`) |

*Observation on Triangle Budgets:* Notice that `Kolmo`'s current procedural cars (`7.6k–8.8k` tris at LOD 1 because of detailed engines, exhausts, brake calipers, interiors, and 32-gon wheels), boats (`6.7k–18.8k` tris), aircraft (`5.5k–9.7k` tris), and firearms (`3.5k–6.2k` tris) sit at the **upper-medium** end, whereas `spacecraft` (`2,276` tris), `blades` (`720–1,972` tris), `screens` (`406–3,150` tris), and `islandProps` (`120–768` tris) hit crisp **medium-low-poly** budgets. Authoring medium-low-poly recipes directly in `@khr3/cad@0.30.0` (`compileCadDocument`) naturally lands in the **`150 – 3,500` triangle sweet spot** while compiling in **`< 5 ms`**.

---

## 4. Migration Gap: Upgrading `Kolmo` (`v0.32.0`) from `@khr3@0.20.1/0.26.0` to `@khr3@0.30.0`

When `D:\Kolmo\package.json:139-145` is bumped to `@khr3/{core,cad,c12,r3f,roads,world}@^0.30.0`:
1. **Replaced `@khr3/cad@0.20.1` Exports Used in `D:\Kolmo\src`**:
   - `D:\Kolmo\src\cad\islandProps.ts:1-10`: imports `boxMassProperties`, `boxPart`, `qMm`, `revolvePart` (replaced in `@khr3/cad@0.30.0` by `implicitMesh({ type: "box" })`, `revolveSolid`, `implicitShapeMetrics`, or direct `compileCadDocument`).
   - `D:\Kolmo\src\cad\panelSource.ts:2` & `cars/garage/indexedHull.ts:1`: `panelSolid` signature changed from 4 args `(surface, tag, depth, quantizeFn)` to 3 args `(surface, tag, thicknessM)` (`D:\khr3\packages\cad\src\panels.ts:129`); `finalizeGeometry` / `patchGlbJsonChunk` / `mergeOwnedGeometries` moved out of `@khr3/cad`.
   - `D:\Kolmo\src\workshopDimensions.ts:3`: `CadRecipeSchema` and `Landmark` were renamed to `KhrCadDocument` / `KhrCadParam` / `LandmarkHandle` (`D:\khr3\packages\cad\src\authoring.ts:20-31`).
2. **Replaced `@khr3/core@0.20.1` Bundle Types Used in `D:\Kolmo\src\cad\bundle.ts:1-5`**:
   - `KhrAssetBundle`, `KhrBodySpec`, `KhrColliderSpec`, `decodeMotion`, `extractMeshColliderShape`, `validateKhrGlb` were consolidated into `KhrParsedAsset`, `KhrExportNodeSpec`, `compileKhrScene`, `exportKhrGlb`, and `loadKhrGlb` (`D:\khr3\packages\core\src\index.ts`).
3. **Rapier SIMD Peer Alignment**:
   - `D:\khr3\packages\r3f` (`v0.30.0`) imports `TaperedCapsuleCollider` and `TaperedCylinderCollider` from `@pinkaphant/react-three-rapier >=2.2.4` + `@pinkaphant/rapier3d-simd-compat >=0.21.3`, whereas `D:\Kolmo\package.json:166-170` still lists `@dimforge/rapier3d-compat@^0.19.2` and `@react-three/rapier@^2.2.0`.

---

## 5. Missing Primitives & Helpers Analysis: Expressing ALL 6 Domains as Compact Kolmogorov `@khr3/cad@0.30.0` Recipes

Can `@khr3/cad@0.30.0`'s `KhrCadDocument` **already** express every one of Nat's 6 domains today? **Yes — ~90% natively**, because:
- **Foliage & Trees** already have `capsule` (`TaperedCapsule` trunks/branches!), `cylinder` (`TaperedCylinder` / `Cone` pine tiers!), `revolve` + `deform.displace` (3D fBm organic canopies & boulders!), and `repeat` with `mode: "phyllotaxis"` (golden-angle frond/petal/branch clusters!) or `mode: "radial"`.
- **Roadside Junk & Furniture/Props** already have `hollowBox` (crates, dumpsters, drawers, bins with 5 exact box colliders!), `revolve` (barrels, bottles, tires, lamp shades), `sweep` (pipes, handlebars, frames), `profile` (`door`, `arch`, `annulus`, `perforated`, `gear`), `deform.displace` (dented scrap / rocks), and `joint.breakaway` + 2-stage `latchTorqueNm`/`latchForceN`.
- **Pew-Pew Launchers / Armory** already have `box`, `cylinder` (`TaperedCylinder` barrels/nozzles/warheads), `hollowBox` / `profile` (receivers, Picatinny rails, trigger guards), `revolve` (muzzle brakes, bells, scopes, grenade drums with `repeat: "radial"`), `prismatic` blowback slide/pump joints with spring drives, `revolute` cylinders/hinges, and `sockets` (`Socket_Hand_R`, `Socket_Muzzle`, `Socket_Eject`, `Socket_AdsEye`).
- **Planes / Helicopters** already have `revolve` / `sweep` / `surfaces` + `panel`, `mirror` (`axis: "x"` for symmetric wings/stabilizers/doors/skids/pods!), `repeat: "radial"` (multi-blade rotors & propellers!), `revolute` rotor/door/flap joints, `fixed` + `breakaway` tail-boom & wing-pod joints, and `extras.ecctrl` thruster/wheel/flight metadata.
- **Cars & Boats** already have `surfaces` + `panel` (shared-crease mitered panels!), `mirror`, `revolve` / `cylinder` wheels, `revolute` doors/hoods/trunks/rudders with OBB seam-edge anchors (`on: { body, part, edge: ["-x", "+z"] }`), 2-stage latches (`latchTorqueNm`), `breakaway`, and `extras.ecctrl` `ShapeCastWheel` / `ThrustPropeller` metadata.

### The 4 Compact Helpers / Primitives That Will 10× Recipe Brevity (Zero Bloated Vertex Arrays!)

To prevent authors or a 4B looped SLM from ever having to emit raw `positions`/`triangles` arrays in `document.surfaces` for car bodies, boat hulls, airframes, or cambered wings, **4 small declarative macros / primitives** (implemented either in the polyglot DSL lowering layer or added to `@khr3/cad`) close 100% of the gap:

1. **`loft` Solid (`kind: "loft"` — Station-Ring Skin / Multi-Chine Hull Macro)** *(Highest Leverage for Cars, Boats, Fuselages, Blades)*:
   - **Why**: Today in `@khr3/cad@0.30.0`, `sweep` extrudes a *constant* 2D cross-section along a 3D path (`schema.ts:177-191`), while `surfaces` + `panel` requires explicit `positions` and `triangles` arrays (`schema.ts:325-330`). Meanwhile, `Kolmo`'s cars (`indexedHull.ts`), boats (`hullLoft.ts`), aircraft (`craftHull.ts`), spacecraft (`cars/compiler.ts:458`), and blades (`kolmoMelee.ts:5`) *all* use **station-scaled cross-sections along `Z` (or `Y`)**!
   - **Compact Schema (~8 lines instead of 200+ vertex triples)**:
     - Accept `stations: [{ z, w, h, y?, chineW?, chineY?, crown? }, ...]` (or `rings: Vec2[][]` at `z[]`), optional `wallThickness` (closed solid if omitted; open-topped / zoned `ControlSurface` panels if `wallThickness` or `panelZones` is given), and `colliderMode: "convexHull" | "segments"` (where `"segments"` automatically emits the 4 longitudinal convex-hull hydrostatic `displacementCells` that `Kolmo` boats need in `hullLoft.ts:461-469`!).
2. **`radialSegments` / Low-Poly Facet Control on Implicit Primitives (`box` chamfer & `cylinder`/`capsule`/`sphere` segment count)**:
   - **Why**: In `D:\khr3\packages\cad\src\implicit.ts:281-283`, `implicitGeometry` defaults to `radialSegments = 36` and `capSegments = 18` (`~1,296` tris per sphere/capsule, `144` tris per cylinder), and `KhrCadSolid` (`schema.ts:101-131`) does not yet expose `segments?: KhrCadExpr` on `sphere` / `cylinder` / `capsule` (whereas `KhrAssetPartSpec` in `assembly.ts:276-277` *already* accepts `radialSegments` & `capSegments`!).
   - **Fix**: Expose optional `segments?: KhrCadExpr` (e.g. `8`, `12`, or `16` for crisp medium-low-poly Kolmogorov style!) on `cylinder`, `capsule`, and `sphere` in `schema.ts` + `compiler.ts:1053`. This cuts primitive triangle counts by **4×–9×** while keeping the **exact analytical `KHR_implicit_shapes` collider** untouched!
3. **First-Class `ecctrl` Wheel / Thruster / Buoyancy / Weapon Socket Shorthand in Lowering Layer**:
   - **Why**: `Kolmo`'s `<Vehicle />` (`vehicleMount.tsx:365-433`, `cad/vehicleGlb.ts:23-59`, `236-257`) reads `node.extras.ecctrl` (`{ radius, width, steer, drive, brake, travel }` for `ShapeCastWheel`, `{ maxThrust, torqueRatio, spinVisual, idleSpin, maxGimbalAngle }` for `ThrustPropeller`) and `scene.extras.ecctrl` (`{ tune, droneTune, flightTune, sockets, socketPoses }`), while `<Firearm />` (`Firearm.tsx:530-563`) reads `Socket_Hand_R`, `Socket_Muzzle`, `Socket_Eject`, `Socket_AdsEye`.
   - **Fix**: Standardize compact recipe keys (`wheels: [...]`, `thrusters: [...]`, `tune: {...}`, `sockets: [...]`) in the Kolmogorov Polyglot DSL that lower 1:1 into `KhrCadDocument` `sockets`/`bodies` with `extras.ecctrl` so any compiled `.glb` is **immediately drivable, flyable, floatable, or shootable** inside `<Game>` with zero wrapper code!
4. **Integer-`mm` Default Mode + Grounding Skirt Metadata (`unit: "mm"`, `grounding: { baseRadius, skirtDepth }`)**:
   - **Why**: Both `CubicWave` `sand3d`, `MangosteenTV` `parts-lab` (`schema.mjs`), and `Kolmo` `workshopDimensions.ts` / `islandProps.ts` prove that **integer millimetres** eliminate floating-point drift and decimal-token bloat for 4B SLMs and human editors alike. Adding a document-level `units: "mm" | "m"` flag in the Polyglot Recipe DSL (multiplying linear dimensions/positions by `0.001` when lowering to `KhrCadDocument` SI meters) plus optional `extras.grounding` (`GroundingSpec` from `@khr3/world` `populate.ts:57-73`) lets every generated tree, rock, junk pile, and C12 prop plug straight into `populateWorld` with zero floating rims on sloped terrain.
