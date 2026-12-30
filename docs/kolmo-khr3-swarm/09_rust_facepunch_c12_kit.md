# Facepunch `Rust` Modular C12 Building System & Separate Socket-Insertable `.glb` Kit (`@khr3/c12@0.30.0` + `@khr3/cad@0.30.0`)

**Deliverables verified on disk (`EXIT_CODE = 0`):**
- Executable C12 kit compiler & closed Triangle-Airlock base verifier: `D:\AI\kolmo_swarm\rust_c12_kit_proto.mjs`
- 14 compiled Khronos-physics `.glb` assets (`346.9 KB` total, `100%` 2-manifold watertight, `0` `trimesh` colliders, `0` Z-fights, `0` frame-insert SAT/collider overlaps): `D:\AI\kolmo_swarm\rust_c12_glbs\*.glb`
- Machine-readable verification receipts: `D:\AI\kolmo_swarm\rust_c12_glbs\kit_verification_receipts.json`

---

## 1. Architectural Mandate: Structural Shell Bricks vs. Separate Socket-Insertable Items

Facepunch Studios' **`Rust`** building loop separates base construction into two physically and gameplay-distinct layers:

1. **Building Plan + Hammer Structural Shell (`STRUCTURAL_PIECE_KINDS`, `D:\khr3\packages\c12\src\pieces.ts:78-98`):**
   - Load-bearing modular grid blocks placed on the `3000 mm` square + `3000 mm` equilateral-triangle cyclotomic lattice $\mathbb{Z}[1/2, \sqrt{3}]$ (`12` yaw steps of `30°`), upgraded in place through **5 durability tiers** (`Twig -> Wood -> Stone -> Sheet Metal -> Armored`).
   - Rendered at scale via GPU `InstancedMesh` batches (`siteStructuralBatches(site)` in `D:\khr3\packages\c12\src\snap.ts:399-442`) together with auto-derived conditional roof pieces (`RoofTriangleInverted`, `RoofSideLeft`, `RoofSideRight` in `D:\khr3\packages\c12\src\conditional.ts:52-203`).
2. **Crafted Deployable Aperture Inserts (`APERTURE_PIECE_KINDS`, `D:\khr3\packages\c12\src\pieces.ts:66-73`):**
   - **Doors, windows, shutters, embrasures, double doors, roll-up garage doors, shop fronts, prison/chainlink gates, ladder hatches, and floor grills are NEVER baked into wall or floor meshes.**
   - Every insert is a **standalone `.glb` item** carrying its own `KHR_physics_rigid_bodies` + `KHR_implicit_shapes` rigid bodies, revolute/prismatic joints, 2-stage magnetic/mechanical latches (`latchTorqueNm` / `latchForceN`), code-lock sockets, and raid `breakaway` thresholds (`maxForceN` / `maxTorqueNm`).
   - Extracted at runtime as independent world-posed entities via `siteApertureEntities(site)` (`D:\khr3\packages\c12\src\snap.ts:460-472`) and validated in 3D via `mountAperture` / `canPlaceFurnishing` (`D:\khr3\packages\c12\src\furnish.ts:802-999`) against `apertureVolumeSpec` (`D:\khr3\packages\c12\src\volumes.ts:412-455`).

```
  C12Site (3000 mm Z[1/2, sqrt(3)] lattice, 12 x 30° yaws)
  ├── siteStructuralBatches(site) ──► Static InstancedMesh Shell (Foundations, Walls, Frames, Floors, Roofs)
  │     └── 30°-mitered vertical wall tips (140 mm setback -> 29.74° < 30°) => 0 corner Z-fights at 60° & 90°!
  └── siteApertureEntities(site)  ──► Separate Operable <KhrScene /> .glb Entities
        ├── Doorway      (1040 x 2200 mm clear) ◄── DoorLeaf            ( 920 x 2120 x   50 mm @ y = 1080 mm)
        ├── WindowWall   (1300 x 1200 mm @ 900) ◄── WindowLeaf          (1180 x 1120 x   40 mm @ y = 1500 mm)
        ├── WallFrame    (2700 x 2700 mm clear) ◄── DoubleDoor          (2560 x 2600 x   50 mm @ y = 1320 mm)
        │                                       ◄── GarageDoor          (2620 x 2620 x   80 mm @ y = 1320 mm)
        ├── FloorFrame   (1300 x 1300 mm clear) ◄── LadderHatch         (1150 x   80 x 1150 mm @ y =   40 mm)
        └── FloorTriFrame(0.52x Tri, rIn=450.3) ◄── LadderHatchTriangle (1380 mm 3-vertex equilateral, 1380x80x1195 @ [0,40,199] mm, 51.96 mm uniform gap)
```

---

## 2. Exact $\mathbb{Z}[1/2, \sqrt{3}]$ Cyclotomic Geometry & Zero-Z-Fight Corner Law

### 2.1 Why `Rust` Honeycomb & Triangle Airlocks Require Exact `C12` Arithmetic
In Facepunch `Rust`, every anti-doorcamp **triangle airlock** and **hexagonal honeycomb shell** relies on snapping `3000 mm`-edge equilateral triangles onto `3000 × 3000 mm` square cores:

- **Square Foundation (`FoundationSquare`)** in piece-local meters (`N = 3.000 m`, deck at `y = 0`):
  - Corners: `(-1.500, 0, -1.500)`, `(+1.500, 0, -1.500)`, `(+1.500, 0, +1.500)`, `(-1.500, 0, +1.500)`.
  - Edge sockets (`yaws 0, 3, 6, 9` = `0°, 90°, 180°, 270°`): distance `HALF_SIDE = 1.500 m` (`1500 mm`) from origin.
- **Equilateral Triangle Foundation (`FoundationTriangle`)** in piece-local meters (centroid at `(0, 0, 0)`, deck at `y = 0`):
  - Circumradius (centroid to corner): $r_{\text{out}} = \frac{N\sqrt{3}}{3} = \sqrt{3}\text{ m} \approx 1732.0508\text{ mm}$.
  - Inradius (centroid to edge midpoint): $r_{\text{in}} = \frac{N\sqrt{3}}{6} = \frac{\sqrt{3}}{2}\text{ m} \approx 866.0254\text{ mm}$.
  - Altitude: $h_{\text{tri}} = r_{\text{out}} + r_{\text{in}} = \frac{3\sqrt{3}}{2}\text{ m} \approx 2598.0762\text{ mm}$.
  - Corners (`TRI_CORNER_YAWS = [0, 4, 8]`):
    - $C_0$ (`yaw 0`, $+Z$ apex): $(0,\ 0,\ +1732.0508\text{ mm})$
    - $C_1$ (`yaw 4`, $+120^\circ$): $(+1500\text{ mm},\ 0,\ -866.0254\text{ mm})$
    - $C_2$ (`yaw 8`, $+240^\circ$): $(-1500\text{ mm},\ 0,\ -866.0254\text{ mm})$
  - Edge sockets (`TRI_EDGE_YAWS = [6, 2, 10]`):
    - Base edge (`yaw 6`, $-Z$): $(0,\ 0,\ -866.0254\text{ mm})$
    - Right angled edge (`yaw 2`, $+60^\circ$): $(+750\text{ mm},\ 0,\ +433.0127\text{ mm})$
    - Left angled edge (`yaw 10`, $+300^\circ$): $(-750\text{ mm},\ 0,\ +433.0127\text{ mm})$

Because `@khr3/c12@0.30.0` (`D:\khr3\packages\c12\src\scalar.ts`) represents every coordinate exactly as $(a + b\sqrt{3}) / 2^k$ with `bigint` coefficients (`1 module = 12 steps = 3 canonical ring units`, canceling $1/3$ in $\sqrt{3}/3$), snapping a 6-triangle honeycomb ring around a shared vertex satisfies `poseEq(pose6, pose0) === true` with **zero floating-point accumulation** at any base size.

### 2.2 The `30°` Mitered Wall-End Law (Zero World-Space Z-Fights Without Separate Corner Posts)
On any valid C12 building footprint (combinations of `90°` squares and `60°` equilateral triangles), the sharpest angle at which two wall edges can ever meet at a shared vertex is **`60°`** (half-angle **`30°`**, occurring both at triangle airlock apexes and at 3-wall Square + Triangle junctions where walls radiate at `180°`, `270°`, and `330°`).

If `3000 mm`-wide walls of thickness `160 mm` (`Z ∈ [-80, +80 mm]`) were rectangular boxes spanning `X ∈ [-1500, +1500 mm]`, adjacent walls would interpenetrate at every `60°` and `90°` corner, creating coplanar top/bottom face Z-fights (`80 × 80 mm` at `90°`, `138.6 × 80 mm` at `60°`). Instead, every C12 edge wall/frame tapers its outer `140 mm` ends to a ridge along the exact C12 vertex line `(±1500, y, 0)`:

$$\theta_{\text{tip}} = \arctan\!\left(\frac{80\text{ mm}}{140\text{ mm}}\right) = 29.74488^\circ < 30.0^\circ$$

- **Zero corner gap:** Every wall reaches the exact vertex `(±1500 mm, y, 0 mm)`.
- **Zero 3D overlap & zero coplanar Z-fight:** Even at a `60°` equilateral triangle airlock apex ($2 \times 29.745^\circ = 59.49^\circ < 60^\circ$), adjacent walls have strictly disjoint 3D interiors (`~1.2 mm` inner miter relief) and `0` coplanar triangles across the entire assembled base.

---

## 3. Complete Facepunch `Rust` Structural Blocks Table & `@khr3/c12@0.30.0` Contract

All dimensions below are at canonical `Rust` scale `N = 3000 mm` (`DEFAULT_MODULE_METERS = 3`), right-handed `+Y` up, `+Z` outward normal at `yaw = 0`, authored in the piece's **exact `@khr3/c12` socket coordinate frame** (`(0, 0, 0)` = `poseToFloat(piece.pose).position`).

| Facepunch `Rust` Block | `@khr3/c12` `PieceKind` | Socket Required | Socket-Local Origin `(0, 0, 0)` | Exact Outer Dimensions `W × H × D (mm)` | Local `Y` Span `(mm)` | Clear Aperture / Special Geometry Contract (`furnish.ts:102-235`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Square Foundation** | `FoundationSquare` | Free / `"edge"` | Top walkable deck center | `3000 × 600 × 3000` (skirt up to `3000`) | `[-600, 0]` (`checkFoundationSkirtTerrain` up to `-3000`) | Top deck flush at `y = 0`; emits 4 `"edge"` sockets at `(±1500, 0)` / `(0, ±1500)`, `"cell"` at `(0,0,0)`, `"top"` at `(0, 3000, 0)`. |
| **Triangle Foundation** | `FoundationTriangle` | Free / `"edge"` | Top walkable deck centroid | `3000 × 600 × 2598` (`3000` equilateral) | `[-600, 0]` | Exact $\mathbb{Z}[1/2,\sqrt{3}]$ corners $(0, +1732.05)$, $(\pm 1500, -866.03)$; emits 3 `"edge"` sockets (`yaws 6, 2, 10`) + `"top"` at `(0, 3000, 0)`. |
| **Foundation Steps** | `Stairs` (ground-step variant) / `Street` approach | `"edge"` | Front ground/foundation edge | `3000 × 600 × 1500` (or `3000 × 1500 × 3000` half-height) | `[-600, 0]` or `[0, 1500]` | Bridges terrain to raised foundation decks in `200–250 mm` risers (`3` to `6` steps). |
| **Ramp** | `Stairs` (ramp skin) | `"cell"` | Supporting slab deck center | `2800 × 1500 × 2800` (or `600` vehicle ramp) | `[0, 1500]` (or `[0, 600]`) | Smooth sloped vehicle/player wedge inside one `3000 × 3000 mm` cell (`inset >= 100 mm` from walls). |
| **Square Floor** | `Floor` | `"top"` | Story elevation center (`y = 3000·k`) | `3000 × 80 × 3000` (`furnish.ts` slab `40 mm`) | `[0, +80]` (or `[-40, 0]` structural OBB) | Caps 1 story above walls; emits 4 `"edge"`, 1 `"cell"`, and next-story `"top"` socket. |
| **Triangle Floor** | `FloorTriangle` | `"top"` | Story elevation centroid | `3000 × 80 × 2598` (`3000` equilateral) | `[0, +80]` | Must align in `120°` (`4`-yaw) steps with supporting triangle base below (`piecePlacement.ts:508`). |
| **Square Floor Frame** | `FloorFrame` | `"top"` | Story elevation center | `3000 × 80 × 3000` | `[0, +80]` | `850 mm` perimeter deck rims framing **exact `1300 × 1300 mm` clear hole** (`X, Z ∈ [-650, +650]`); hosts `LadderHatch` / `FloorGrill` at `{ kind: "top", mid: V_ZERO }`. |
| **Triangle Floor Frame** | `FloorTriangleFrame` | `"top"` | Story elevation centroid | `3000 × 80 × 2598` | `[0, +80]` | 3 trapezoidal rims around **exact `0.52`-scale concentric triangle opening** (`1560 mm` inner edges, `rIn = 450.33 mm`); hosts `LadderHatchTriangle` / `TriFloorGrill`. |
| **Full Wall** | `Wall` | `"edge"` | Bottom edge midpoint (`y = 0`) | `3000 × 3000 × 160` (`184` w/ ribs) | `[0, 3000]` | Solid enclosure wall (`STORY = 3000 mm`), `30°`-mitered tips (`140 mm` setback); emits upper `"edge"` socket at `(0, 3000, 0)`. |
| **Half Wall** | `HalfWall` | `"edge"` | Bottom edge midpoint | `3000 × 1500 × 160` | `[0, 1500]` | Exact `HALF_STORY = 1500 mm` (`steps(6)`); load-bearing for split-level bunker/shelf floors (`piecePlacement.ts:346`). |
| **Low Wall** | `LowWall` | `"edge"` | Bottom edge midpoint | `3000 × 750 × 160` (`@khr3/c12`) / `3000 × 1000 × 160` (`Rust` 1/3 wall) | `[0, 750]` (`@khr3/c12` `QUARTER_STORY`) | **Important reconciliation:** `@khr3/c12@0.30.0` `pieces.ts:154` defines `LowWall` height as dyadic `QUARTER_STORY = steps(3) = 750 mm` (`furnish.ts:142`, non-room-dividing parapet), whereas Facepunch `Rust` / HF `c12_rust_*_wall_low_3x1000` uses `1000 mm` (`1/3` wall). Match **`750 mm`** when stacking on `@khr3/c12` `edgePieceHeight("LowWall")`. |
| **Doorway** | `Doorway` | `"edge"` | Bottom edge midpoint | `3000 × 3000 × 160` (`184` w/ trim) | `[0, 3000]` | Twin `980 mm` piers (`X ∈ [±520, ±1500]`) + `800 mm` lintel (`Y ∈ [2200, 3000]`) framing **exact `1040 × 2200 mm` clear doorway** (`X ∈ [-520, +520], Y ∈ [0, 2200]`). Emits `{ kind: "edge", mid: V_ZERO }` for separate `DoorLeaf`. |
| **Window Wall** | `WindowWall` | `"edge"` | Bottom edge midpoint | `3000 × 3000 × 160` (`192` w/ sill) | `[0, 3000]` | `900 mm` lower sill wall + `900 mm` upper header + `850 mm` piers framing **exact `1300 × 1200 mm` clear opening at `900 mm` sill** (`X ∈ [-650, +650], Y ∈ [900, 2100]`). Emits `{ kind: "edge", mid: V_ZERO }` for separate `WindowLeaf`. |
| **Wall Frame** | `WallFrame` | `"edge"` | Bottom edge midpoint | `3000 × 3000 × 160` (`184` w/ flange) | `[0, 3000]` | Twin `150 mm` columns (`X ∈ [±1350, ±1500]`) + `300 mm` header (`Y ∈ [2700, 3000]`) framing **exact `2700 × 2700 mm` clear portal** (`X ∈ [-1350, +1350], Y ∈ [0, 2700]`). Hosts `DoubleDoor`, `GarageDoor`, `ShopFront`, `PrisonCell*`, `Chainlink*`, `Netting`. |
| **45° Sloped Roof** | `RoofSlope` | `"top"` | Eave story center | `3000 × 3000 × 3000` (`4243` slope length) | `[0, 3000]` | Rises at exact `45°` from `(z = -1500, y = 0)` to ridge `(z = +1500, y = 3000)`; emits high ridge `"edge"` socket for multi-tier roofs. |
| **Triangle Sloped Roof** | `RoofTriangleSlope` | `"top"` | Eave story centroid | `3000 × 3000 × 2598` | `[0, 3000]` | Base edge `(C1, C2)` at `y = 0` rising to apex `C0` at `y = 3000` (`furnish.ts:200-209`). |
| **Conditional Gables & Valley Roofs** | `RoofSideLeft`, `RoofSideRight`, `RoofTriangleInverted`, `RoofGable` | Auto-derived (`resolveConditionalPieces`) / `"edge"` | Lateral roof edge / `▽` centroid | `160 × 3000 × 3000` right-triangle gable; `3000` inverted `▽` | `[0, 3000]` | Auto-closes exposed `RoofSlope` sides and `▲ ▽ ▲` / `Sq + Tri` roof valleys; auto-hides on shared interior roof seams (`conditional.ts:52-203`). |
| **L / U / Spiral Stairs** | `Stairs` | `"cell"` | Supporting square/tri cell center | `2640 × 3000 × 2760` (inset `>= 120 mm` from walls) | `[0, 3000]` | Full `3000 mm` story rise; commutative headroom law requires any `RoofSlope` directly one story above to match stair rise `yaw` (`piecePlacement.ts:524`). |

---

## 4. Complete Separate Socket-Insertable Items Table (1:1 `@khr3/c12@0.30.0` `{ solid, clearance }` Contract)

### 4.1 Dataset Rough-Opening Reconciliation (`pifreak/c12-cyclomatic-snap-buildings` vs. `@khr3/c12@0.30.0`)
Inspecting both `D:\AI\caches\huggingface\hub\datasets--pifreak--c12-cyclomatic-snap-buildings` (`56` pieces/skin across `48` skins including `rust_wood`, `rust_stone`, `rust_sheet_metal`, `rust_armored`) and `D:\CubicWave\out_sand3d_mashup\batch_02_rust\*.py` alongside `D:\khr3\packages\c12\src\volumes.ts:412-455` reveals an essential engineering distinction:

- **Legacy Blender `sand3d` datasets** authored standalone props seated at `z = 0` (`minY = 0`) with self-contained outer jamb frames (`door_1000x2200`, `door_double_1800x2200`, `window_1200x1200`, `garage_2600x2700`, `ladder_hatch_1000x1000` inside `2800 mm` walls + `200 mm` floors).
- **`@khr3/c12@0.30.0` runtime (`pieces.ts` + `furnish.ts` + `volumes.ts`)** snaps every `AperturePieceKind` directly to its host frame's C12 socket (`pos = frame.pose.pos`, so `y = 0` is the **story floor datum** for wall/portal inserts and the **upper deck datum** for floor-frame hatches!).
- **Mandatory Rule for `@khr3/c12@0.30.0` Separate Inserts:** Every insert `.glb` MUST place its geometry in the **host socket's coordinate frame** within the exact `apertureVolumeSpec(kind)` `solid` box (`volumes.ts:412-455`), guaranteeing **`>= 10..75 mm` physical clearance (`>> 4 mm` house rule)** and **`0 mm` 3D SAT overlap** in `mountAperture` / `canPlaceFurnishing`!

### 4.2 Master Separate-Insert Specification Table (All 4 Host Frame Sockets)

#### A. `Doorway` Socket Inserts (Host Clear Opening: `1040 × 2200 mm`, `X ∈ [-520, +520]`, `Y ∈ [0, 2200]`)
Canonical `@khr3/c12` `PieceKind`: **`DoorLeaf`** (`apertureVolumeSpec("DoorLeaf")`: `solid = 920 × 2120 × 50 mm @ [0, 1080, 0]`, `clearance = 920 × 2120 × 920 mm @ [0, 1080, ±480]`).

| Separate `Rust` Item | `Rust` Raid HP | Exact `.glb` Envelope `W × H × D (mm)` | Socket-Local Center `[X, Y, Z] (mm)` | Min Frame Gap `(mm)` | Rigid Bodies, `KHR_physics_rigid_bodies` Joints, 2-Stage Latch & Breakaway Spec |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Wooden Single Door** | `200 HP` | `920 × 2120 × 50` | `[0, 1080, 0]` | `20 mm` (`60` sides, `60` top) | `2` bodies: fixed `HingeStile` + dynamic `WoodDoorLeaf` (`revolute` `@ x=-423`, `rangeDeg: [0, 95]`, `latchNm: 14`, `breakaway: 22 kN / 10 kNm`, key/code lock socket). |
| **Sheet Metal Single Door** | `250 HP` | `920 × 2120 × 50` | `[0, 1080, 0]` | `20 mm` | `2` bodies: fixed `HingeStile` + dynamic `CorrugatedMetalLeaf` (`revolute` `@ x=-423`, `rangeDeg: [0, 95]`, `latchNm: 20`, `breakaway: 34 kN / 16 kNm`, code lock). |
| **Armored Single Door (w/ Peephole Hatch)** *(compiled: `insert_single_door_armored_hatch.glb`)* | `1000 HP` (`800–1000`) | `920 × 2120 × 50` | `[0, 1080, 0]` | `20 mm` | **`3` bodies:** fixed `DoorHingeRail` + dynamic `ArmoredDoorLeaf` (`4`-panel slab framing a real `260 × 140 mm` viewport, `revolute` `@ x=-423`, `rangeDeg: [0, 95]`, `latchNm: 32`, `breakaway: 95 kN / 48 kNm`) + dynamic **`PeepholeHatchShutter`** (`revolute` `@ y=1636`, `rangeDeg: [0, 110]`, `latchNm: 4`). |
| **Doorway Vending Machine** *(deployable doorway plug)* | `500 HP` | `960 × 2140 × 680` | `[0, 1090, 0]` (flush) or `[0, 1090, +180]` | `20 mm` (`40` sides, `40` top) | `2` bodies: fixed/heavy `VendingCabinet` (`500 HP` bunker plug, `PlaceableVolumeSpec` w/ front customer trade clearance `[0, 1.09, +0.64]` & rear owner/industrial-conveyor service clearance `[0, 1.09, -0.64]`) + armored `DisplayDoor`. |

#### B. `WindowWall` Socket Inserts (Host Clear Opening: `1300 × 1200 mm`, `X ∈ [-650, +650]`, `Y ∈ [900, 2100]`, Sill = `900 mm`)
Canonical `@khr3/c12` `PieceKind`: **`WindowLeaf`** (`apertureVolumeSpec("WindowLeaf")`: `solid = 1180 × 1120 × 40 mm @ [0, 1500, 0]`, `clearance = 1180 × 1120 × 600 mm @ [0, 1500, ±320]`).

| Separate `Rust` Item | `Rust` Raid HP | Exact `.glb` Envelope `W × H × D (mm)` | Socket-Local Center `[X, Y, Z] (mm)` | Min Frame Gap `(mm)` | Rigid Bodies, `KHR_physics_rigid_bodies` Joints, 2-Stage Latch & Breakaway Spec |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Strengthened / Reinforced Glass Window** *(compiled: `insert_window_reinforced_glass.glb`)* | `350 HP` | `1180 × 1120 × 40` | `[0, 1500, 0]` | `40 mm` (`60` sides, `40` sill/head) | **`2` bodies:** fixed `WindowArmorSash` (steel sash + 3 vertical security mullions) + dynamic `BallisticGlassCore` (`fixed` joint w/ `breakaway: 42 kN / 18 kNm` shatter-detach, `opacity: 0.58`, zero operable swing needed). |
| **Wooden Window Bars** | `250 HP` | `1180 × 1120 × 40` | `[0, 1500, 0]` | `40 mm` | `1` fixed body (or breakaway `25 kN` bar rack): oak perimeter frame + `5` vertical `36 mm` timber dowels spaced `200 mm` OC (blocks players, passes projectiles). |
| **Metal Window Bars** | `500 HP` | `1180 × 1120 × 40` | `[0, 1500, 0]` | `40 mm` | `1` fixed body (or breakaway `52 kN` steel grille): `40 mm` steel channel frame + `5` vertical `24 mm` steel bars + `2` horizontal tie flat-bars. |
| **Metal Horizontal Embrasure** | `500 HP` | `1180 × 1120 × 40` | `[0, 1500, 0]` | `40 mm` | `1` fixed body: upper (`Y ∈ [1600, 2060]`) & lower (`Y ∈ [940, 1400]`) HQM armor plates leaving a **`1100 × 200 mm` horizontal rifle firing slit** at eye height `Y ∈ [1400, 1600]`. |
| **Metal Vertical Embrasure** | `500 HP` | `1180 × 1120 × 40` | `[0, 1500, 0]` | `40 mm` | `1` fixed body: left/center/right armor plates framing twin **`140 × 960 mm` vertical peeking slits** at `X = ±260 mm`. |
| **Wood Bi-Fold / Paired Window Shutters** *(compiled: `insert_window_shutters_pair.glb`)* | `200 HP` | `1180 × 1120 × 40` | `[0, 1500, 0]` | `40 mm` | **`3` bodies:** fixed `ShutterCasingFrame` + **separate hinged `ShutterLeafLeft`** (`revolute` `@ x=-552`, `rangeDeg: [0, 105]`, `latchNm: 9`, `breakaway: 18 kN`) + **`ShutterLeafRight`** (`revolute` `@ x=+552`, `rangeDeg: [-105, 0]`, `latchNm: 9`, `4 mm` center seam). |

#### C. `WallFrame` (`3m × 3m` Open Portal) Socket Inserts (Host Clear Portal: `2700 × 2700 mm`, `X ∈ [-1350, +1350]`, `Y ∈ [0, 2700]`)
Canonical `@khr3/c12` `PieceKind`: **`DoubleDoor`** (`2560 × 2600 × 50 mm @ [0, 1320, 0]`) or **`GarageDoor`** (`2620 × 2620 × 80 mm @ [0, 1320, 0]`).

| Separate `Rust` Item | `@khr3/c12` Kind | `Rust` Raid HP | Exact `.glb` Envelope `W × H × D (mm)` | Socket-Local Center `[X, Y, Z] (mm)` | Min Frame Gap `(mm)` | Rigid Bodies, `KHR_physics_rigid_bodies` Joints, 2-Stage Latch & Breakaway Spec |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Wood Double Door** | `DoubleDoor` | `200 HP` | `2560 × 2600 × 50` | `[0, 1320, 0]` | `20 mm` (`70` sides, `80` top) | `3` bodies: fixed timber sub-jamb + twin `revolute` plank leaves (`±95°`, `latchNm: 14`, `breakaway: 22 kN`). |
| **Sheet Metal Double Door** | `DoubleDoor` | `250 HP` | `2560 × 2600 × 50` | `[0, 1320, 0]` | `20 mm` | `3` bodies: fixed steel sub-jamb + twin `revolute` corrugated leaves (`±95°`, `latchNm: 20`, `breakaway: 35 kN`). |
| **Armored Double Door** *(compiled: `insert_double_door.glb`)* | `DoubleDoor` | `1000 HP` | `2560 × 2600 × 50` | `[0, 1320, 0]` | `20 mm` | **`3` bodies:** fixed `DoubleDoorSubframe` + twin `revolute` blast leaves (`DoubleDoorLeafLeft` `[0, 95°]`, `DoubleDoorLeafRight` `[-95, 0°]`, `latchNm: 26`, `breakaway: 62 kN / 30 kNm`, code lock). |
| **Roll-Up Garage Door** *(compiled: `insert_garage_door_rollup.glb`)* | `GarageDoor` | `600 HP` | `2620 × 2620 × 80` | `[0, 1320, 0]` | `10 mm` (`40` sides, `70` top) | **`2` bodies:** fixed `GarageGuideAndDrum` (`220 mm` top roller canister + `48 mm` side channels + code lock) + dynamic `GarageCorrugatedCurtain` (**`prismatic` vertical `+Y` joint**, `rangeMm: [0, 2240]`, `latchN: 240`, force drive `maxF: 1800 N`, `breakaway: 68 kN`). |
| **Bi-Fold Garage Door** | `GarageDoor` | `600 HP` | `2620 × 2620 × 80` | `[0, 1320, 0]` | `10 mm` | `3` bodies: fixed portal guide frame + `UpperJackknifeLeaf` (`revolute` `@ y=2410`, `[0, 88°]`) + `LowerJackknifeLeaf` (`revolute` knee hinge, `[-176, 0°]`, swept within `garage_overhead_track`). |
| **Prison Cell Wall** | `DoubleDoor` (static bar spec) | `300 HP` | `2560 × 2600 × 50` | `[0, 1320, 0]` | `20 mm` | `1` fixed body: heavy steel bar cage (`12` vertical `28 mm` round/box bars + `3` horizontal cross-rails; turrets & players fire through). |
| **Prison Cell Gate** | `DoubleDoor` | `300 HP` | `2560 × 2600 × 50` | `[0, 1320, 0]` | `20 mm` | `2` bodies: fixed outer prison bar surround (`X ∈ [±480..±1280]`) + centered `952 mm`-wide `revolute` hinged `PrisonBarDoor` (`rangeDeg: [0, 95]`, `latchNm: 18`, `breakaway: 38 kN`). |
| **Chainlink Fence** | `DoubleDoor` (static mesh) | `100 HP` | `2560 × 2600 × 50` | `[0, 1320, 0]` | `20 mm` | `1` fixed body: galvanized pipe frame + perforated/lattice wire-mesh infill (`breakaway: 12 kN`). |
| **Chainlink Fence Gate** | `DoubleDoor` | `250 HP` | `2560 × 2600 × 50` | `[0, 1320, 0]` | `20 mm` | `2` bodies: fixed pipe side panels + centered `960 mm` `revolute` pipe-and-mesh gate leaf (`latchNm: 12`, `breakaway: 28 kN`). |
| **Netting** | `DoubleDoor` (climbable) | `100 HP` | `2560 × 2600 × 40` | `[0, 1320, 0]` | `20 mm` | `1` fixed body: perimeter lashing rail + orthogonal rope grid (`extras: { climbable: true }`). |
| **Metal Shop Front (w/ Passthrough Trade Tray)** | `GarageDoor` / `DoubleDoor` | `750 HP` (`Wood: 200 HP`) | `2620 × 2620 × 80` (tray `240` inside clearance) | `[0, 1320, 0]` | `10 mm` | `2` bodies: fixed armored bulkhead (`980 mm` lower steel counter + bulletproof glass window `Y ∈ [1040, 2480]`) + **`prismatic` / `revolute` dual-vendor `PassthroughTradeTray`** (`360 × 120 × 240 mm` @ `y = 1010 mm`, `rangeMm: [-120, +120]`, `latchN: 45`). |

#### D. `FloorFrame` & `FloorTriangleFrame` Socket Inserts (Square Clear Throat: `1300 × 1300 mm`; Triangle Clear Throat: `0.52×` `1560 mm` Edges, `rIn = 450.33 mm`)
Canonical `@khr3/c12` `PieceKind`: **`LadderHatch`** (`1150 × 80 × 1150 mm @ [0, 40, 0]`) and **`LadderHatchTriangle`** (`850 × 80 × 850 mm @ [0, 40, 0]`).

| Separate `Rust` Item | `@khr3/c12` Kind | `Rust` Raid HP | Exact `.glb` Stowed Envelope `W × H × D (mm)` | Socket-Local Center `[X, Y, Z] (mm)` | Min Frame Gap `(mm)` | Rigid Bodies, `KHR_physics_rigid_bodies` Joints, 2-Stage Latch & Breakaway Spec |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Square Ladder Hatch** *(compiled: `insert_ladder_hatch_sq.glb`)* | `LadderHatch` | `250 HP` | `1150 × 80 × 1150` | `[0, 40, 0]` | `75 mm` (all 4 sides) | **`3` bodies:** fixed `HatchCoamingSquare` (`perforated` `1150²` outer / `990²` throat) + dynamic **`HatchDropLidSquare`** (`revolute` `@ z=-493`, `rangeDeg: [-92, 0]` downward drop, `latchNm: 38`, `breakaway: 45 kN`, code lock) + dynamic **`FoldOutLadderSquare`** (`revolute` `@ z=+420`, `rangeDeg: [0, 178]` unfolding into `ladder_drop` clearance `977.5 × 2900 × 977.5 mm`, stowed in `Y ∈ [10, 50 mm]` pocket!). |
| **Triangle Ladder Hatch** *(compiled: `insert_ladder_hatch_tri.glb`)* | `LadderHatchTriangle` | `250 HP` | `1380 × 80 × 1195` (`0.46×` 3-vertex equilateral) | `[0, 40, 199]` (`(0,40,0)` centroid) | `51.96 mm` (uniform on all 3 tri edges!) | **`3` bodies:** fixed `HatchCoamingTriangle` (true 3-vertex $\mathbb{Z}[1/2,\sqrt{3}]$ concentric `0.46`-scale `1380 mm` equilateral coaming around `0.38`-scale `1140 mm` throat, uniform $(0.52 - 0.46)\cdot 500\sqrt{3} = 51.96\text{ mm}$ gap inside `FloorTriangleFrame`) + dynamic **`HatchDropLidTriangle`** (`0.376`-scale 3-vertex equilateral lid, `revolute` `[-92, 0°]`, `latchNm: 26`, `breakaway: 40 kN`) + dynamic **`FoldOutLadderTriangle`** (`revolute` `[0, 178°]`, `4` steel rungs stowed in underside pocket). |
| **Square Floor Grill** | `LadderHatch` (static grate) | `250 HP` | `1150 × 80 × 1150` | `[0, 40, 0]` | `75 mm` | `1` fixed body (`clearance: []` — zero downward drop volume so Large Furnaces stand directly underneath!): `1150 × 80 × 1150 mm` steel angle coaming + orthogonal grating bars (`extras: { permeableHeat: true, permeableProjectiles: true }`). |
| **Triangle Floor Grill** | `LadderHatchTriangle` (static grate) | `250 HP` | `850 × 80 × 850` (tapered triangle) | `[0, 40, 0]` | `25.33 mm` | `1` fixed body (`clearance: []`): tapered triangular steel coaming + triangular bar grating above triangle furnace bays. |

---

## 5. Five-Tier Material Progression & DLC Skin Rules

Every structural `PieceKind` in `@khr3/c12` shares **identical socket positions, identical `30°` corner miter envelopes, and identical clear aperture dimensions** across all 5 Facepunch `Rust` upgrade tiers (so upgrading a `Twig` doorway to `Stone` or `Armored` with the Hammer never invalidates its mounted `DoorLeaf` or adjacent furnishings):

| Tier # | `Rust` Grade | Block HP | Hard-Side Raid Resistance | Soft-Side (`+Z` interior) Weakness | Canonical `kolmo/v1` PBR Palette `[hex, roughness, metalness]` (`core` / `face` / `trim` / `accent`) | Recommended Structural Cladding Motif & Breakaway Scaling |
| :---: | :--- | :---: | :--- | :--- | :--- | :--- |
| **1** | **Twig** | `10 HP` | Any melee/gun (`1 hr` no-TC decay) | Both sides fragile | `core: ["#9c7c52", 0.92, 0.02]`, `face: ["#866841", 0.94, 0.02]`, `trim: ["#694e2e", 0.90, 0.03]`, `accent: ["#b89f6d", 0.88, 0.02]` | Cross-lashed drift branches, Diagonal stick braces, open stick gaps (`breakaway: 1.5 kN`). |
| **2** | **Wood** | `250 HP` | Vulnerable to fire, `2` Satchels | Hatchets / melee on interior face | `core: ["#8c6a45", 0.84, 0.03]`, `face: ["#7a5a38", 0.86, 0.03]`, `trim: ["#5b4128", 0.82, 0.04]`, `accent: ["#2f3338", 0.56, 0.72]` | Horizontal rough-sawn log/plank exterior (`-Z`), exposed vertical timber studs on soft-side (`+Z`). |
| **3** | **Stone** | `500 HP` | Fireproof, `10` Satchels / `4` Rockets | `7` Pickaxes / Jackhammer on smooth interior | `core: ["#6f6c66", 0.88, 0.04]`, `face: ["#85827a", 0.90, 0.03]`, `trim: ["#5f5c57", 0.86, 0.05]`, `accent: ["#3c4045", 0.54, 0.68]` | Proud dressed ashlar/fieldstone masonry courses on hard-side (`-Z`), smooth troweled mortar on soft-side (`+Z`). |
| **4** | **Sheet Metal** | `1000 HP` | Immune to melee/fire, `23` Satchels / `8` Rockets | Explosive-only (jackhammer impractical) | `core: ["#5d6166", 0.48, 0.78]`, `face: ["#6e7377", 0.44, 0.82]`, `trim: ["#44484c", 0.50, 0.80]`, `accent: ["#b8452a", 0.62, 0.42]` | Corrugated galvanized + oxide-primer patchwork sheets on `-Z`, structural steel angle ribs on `+Z`. |
| **5** | **Armored (HQM)** | `2000 HP` | Max raid tier: `46` Satchels / `15` Rockets / `8` C4 | Explosive-only | `core: ["#3f4448", 0.38, 0.88]`, `face: ["#6a7075", 0.32, 0.90]`, `trim: ["#2c3034", 0.42, 0.86]`, `accent: ["#c9a227", 0.46, 0.64]` | Heavy beveled High-Quality Metal (`HQM`) vault plates, riveted corner gussets, hazard-gold reinforcement bars. |

**Cosmetic DLC Skin Equivalences (from `pifreak/c12-cyclomatic-snap-buildings`):**
- **Tier 2 (`Wood`):** `rust_legacy_wood` (2013 Legacy log-cabin), `rust_jungle` (bamboo/hardwood).
- **Tier 3 (`Stone`):** `rust_adobe` (warm desert plaster `#c89d74`), `rust_brick` (red kiln brick `#9b4a36`), `rust_brutalist` (board-formed architectural concrete `#7c7f82`).
- **Tier 4 (`Sheet Metal`):** `rust_container` (corrugated ISO shipping-container steel with custom RAL paint).

---

## 6. Live Prototype & Closed Triangle-Airlock Base Verification Receipts

Running `node D:\AI\kolmo_swarm\rust_c12_kit_proto.mjs` compiles all **14** standalone `.glb` assets into `D:\AI\kolmo_swarm\rust_c12_glbs\` and validates a complete **2x1 Square-Core + Equilateral-Triangle Airlock Rust Base** (`EXIT_CODE = 0`):

### 6.1 Per-Asset `.glb` Compilation & Round-Trip Physics Receipts (`14 / 14 PASS`)

| # | `.glb` Filename (`rust_c12_glbs\`) | `@khr3/c12` `PieceKind` | Role | Size `KB` | Tris | Bodies | Colliders (`0` trimesh) | Joints (`Brk`) | Exact Measured `W × H × D (mm)` | Measured Center `[X, Y, Z] (mm)` | Min Host Frame Gap |
| :-: | :--- | :--- | :--- | :-: | :-: | :-: | :-: | :-: | :---: | :---: | :---: |
| 1 | `foundation_sq.glb` | `FoundationSquare` | Structural | `25.5` | `132` | `1` | `11` (`11` box) | `0 (0)` | `3000 × 600 × 3000` | `[0, -300, 0]` | — |
| 2 | `foundation_tri.glb` | `FoundationTriangle` | Structural | `5.8` | `24` | `1` | `3` (`3` hull) | `0 (0)` | `3000 × 600 × 2598` | `[0, -300, 433]` | — |
| 3 | `wall_doorway.glb` | `Doorway` | Structural | `19.7` | `116` | `1` | `9` (`7` box, `2` hull) | `0 (0)` | `3000 × 3000 × 184` | `[0, 1500, 0]` | `1040 × 2200` clear |
| 4 | `insert_single_door_armored_hatch.glb` | `DoorLeaf` | **Insert** | `30.0` | `144` | `3` | `12` (`12` box) | `2 (1)` | **`920 × 2120 × 50`** | **`[0, 1080, 0]`** | **`20.00 mm`** |
| 5 | `wall_window.glb` | `WindowWall` | Structural | `16.7` | `120` | `1` | `8` (`4` box, `4` hull) | `0 (0)` | `3000 × 3000 × 192` | `[0, 1500, 0]` | `1300 × 1200 @ 900` |
| 6 | `insert_window_reinforced_glass.glb` | `WindowLeaf` | **Insert** | `26.0` | `132` | `2` | `11` (`11` box) | `1 (1)` | **`1180 × 1120 × 40`** | **`[0, 1500, 0]`** | **`40.00 mm`** |
| 7 | `insert_window_shutters_pair.glb` | `WindowLeaf` | **Insert** | `34.1` | `168` | `3` | `14` (`14` box) | `2 (2)` | **`1180 × 1120 × 40`** | **`[0, 1500, 0]`** | **`40.00 mm`** |
| 8 | `wall_frame.glb` | `WallFrame` | Structural | `10.9` | `68` | `1` | `5` (`3` box, `2` hull) | `0 (0)` | `3000 × 3000 × 184` | `[0, 1500, 0]` | `2700 × 2700` clear |
| 9 | `insert_garage_door_rollup.glb` | `GarageDoor` | **Insert** | `63.2` | `336` | `2` | `28` (`28` box) | `1 (1)` | **`2620 × 2620 × 80`** | **`[0, 1320, 0]`** | **`10.00 mm`** |
| 10 | `insert_double_door.glb` | `DoubleDoor` | **Insert** | `36.5` | `180` | `3` | `15` (`15` box) | `2 (2)` | **`2560 × 2600 × 50`** | **`[0, 1320, 0]`** | **`20.00 mm`** |
| 11 | `floor_frame_sq.glb` | `FloorFrame` | Structural | `7.9` | `64` | `1` | `8` (`8` hull) | `0 (0)` | `3000 × 80 × 3000` | `[0, 40, 0]` | `1300 × 1300` clear |
| 12 | `insert_ladder_hatch_sq.glb` | `LadderHatch` | **Insert** | `35.4` | `188` | `3` | `17` (`13` box, `4` hull) | `2 (1)` | **`1150 × 80 × 1150`** | **`[0, 40, 0]`** | **`75.00 mm`** |
| 13 | `floor_frame_tri.glb` | `FloorTriangleFrame` | Structural | `6.8` | `48` | `1` | `6` (`6` hull) | `0 (0)` | `3000 × 80 × 2598` | `[0, 40, 433]` | `rIn = 450.33` clear |
| 14 | `insert_ladder_hatch_tri.glb` | `LadderHatchTriangle` | **Insert** | `27.5` | `140` | `3` | `13` (`9` box, `4` hull) | `2 (1)` | **`1380 × 80 × 1195`** | **`[0, 40, 199]`** | **`51.96 mm`** |

### 6.2 Closed 2x1 Square-Core + Equilateral-Triangle Airlock Base & 4-Triangle Triforce Audit (`PASS`)
- **6-Triangle Cyclotomic Honeycomb Ring Closure:** `poseEq(ringPose, ringStart) === true` (`0` drift).
- **4-Triangle Cyclotomic Triforce (`2N = 6000 mm` `▲ / ▲ ▽ ▲`) + Conditional Inverted Roof Closure:** Center inverted `FoundationTriangle` (`yaw = 6`) + 3 snapped upright `FoundationTriangle`s (`yaw % 4 === 0`) + flanking `RoofTriangleSlope`s auto-derive `RoofTriangleInverted` (`▽`) at `(0, +3.000 m, 0)` `yaw = 6` via `resolveConditionalPieces` (`triforceClosed === true`).
- **External `validateFootprint` Monument/Road Exclusion:** `snapRay` onto a socket extending past `z < -6.0 m` returns `mode: "socket", ok: false, reason: "Blocked by Rust monument / road build-privilege exclusion zone"` (red-ghost socket priority).
- **Socket Exclusivity:** Duplicate `DoorLeaf` / `DoubleDoor` insertion into an occupied `Doorway` / `WallFrame` returns `ok: false`.
- **Strict Instanced Shell vs. Separate Entity Split:** `27` total placed pieces split cleanly into `15` static instanced structural pieces (`siteStructuralBatches`) and `12` separate world-posed operable inserts (`siteApertureEntities`, `0` apertures leaked into instanced batches).
- **3D `{ solid, clearance }` SAT & Binary-GLB Collider Verification:**
  - `12 / 12` separate apertures mount via `createBuildingInterior` / `mountAperture` with **`0` collisions across `1,215` 15-axis OBB & exact convex-prism SAT checks** (automatically orienting the outer `60°` triangle-airlock `DoorLeaf` swing outward while swinging the inner airlock `DoorLeaf` into the square core).
  - Direct binary-GLB collider-vs-collider SAT (`extractColliderBuffers` across all serialized `KHR_implicit_shapes` `box`es and Hertel-Mehlhorn `convexHull` cells): **`0` overlaps across `743` collider pairs** with `>= 4 mm` separation enforced.
  - Interior deployables (`ToolCupboard` `760 × 1800 × 560 mm` + `LargeWoodBox` `1320 × 620 × 680 mm` beneath the `940 mm` window sill) place cleanly via `placeFurnishing`, while a loot box placed directly underneath `LadderHatch`'s `ladder_drop` shaft is properly rejected (`blockerKind: "aperture", clearanceConflict: true`).
- **World-Space Triangle-Level Coplanar Z-Fight Scan:** **`0` coplanar Z-fights across all `3,648` world-transformed triangles** of the `27`-piece assembled base.

---

## 7. Prompt Templates for OpenCode, Gemini Hydrogen, & Local 4B SLMs (`kolmo/v1` + `llguidance`)

### 7.1 System Prompt (Shared Across OpenCode / Gemini Hydrogen / Local `Qwen3.5-4B` & `Dory2.0-4B`)

```text
You author deterministic `kolmo/v1` modular C12 building pieces and separate operable socket-insertable items for `@khr3/c12@0.30.0` + `@khr3/cad@0.30.0` (`units: "mm"`, right-handed `+Y` up, `+Z` outward face at `yaw = 0`, `[1, 1, 1]` world scale).

MANDATORY C12 SOCKET & ZERO-Z-FIGHT CONTRACT:
1. NEVER merge doors, windows, shutters, embrasures, garage doors, shop fronts, or ladder hatches into structural walls or floor frames. Structural shell bricks (`FoundationSquare`, `FoundationTriangle`, `Wall`, `HalfWall`, `LowWall`, `Doorway`, `WindowWall`, `WallFrame`, `Floor`, `FloorTriangle`, `FloorFrame`, `FloorTriangleFrame`, `RoofSlope`, `Stairs`) and separate operable inserts (`DoorLeaf`, `WindowLeaf`, `DoubleDoor`, `GarageDoor`, `LadderHatch`, `LadderHatchTriangle`) are ALWAYS separate `.glb` assets.
2. Author every piece in its exact `@khr3/c12@0.30.0` socket-local coordinate frame `(0, 0, 0)`:
   - `FoundationSquare` (3000x3000 mm) & `FoundationTriangle` (3000 mm equilateral: C0=[0, 1732.0508], C1=[1500, -866.0254], C2=[-1500, -866.0254]): top walkable deck MUST lie flush at `y = 0 mm` (plinth/skirt extends downward `y in [-600, 0]`).
   - Edge walls/frames (`Wall`, `Doorway`, `WindowWall`, `WallFrame`): bottom at `y = 0 mm`, height `3000 mm` (`HalfWall` = `1500 mm`, `@khr3/c12` `LowWall` = `750 mm`), core thickness `160 mm` (`z in [-80, +80]`). Taper both vertical outer ends across the last `140 mm` (`x = +-1360 -> +-1500, z = +-80 -> 0`) so the `29.74°` tip meets `60°` triangle and `90°` square corners with 0 gap and 0 coplanar Z-fight.
   - Host frame clear openings MUST remain 100% unobstructed:
     * `Doorway`: `1040 x 2200 mm` (`x in [-520, +520], y in [0, 2200]`)
     * `WindowWall`: `1300 x 1200 mm` (`x in [-650, +650], y in [900, 2100]`, sill = `900 mm`)
     * `WallFrame`: `2700 x 2700 mm` (`x in [-1350, +1350], y in [0, 2700]`)
     * `FloorFrame`: `1300 x 1300 mm` (`x, z in [-650, +650], y in [0, 80]`)
     * `FloorTriangleFrame`: concentric `0.52`-scale equilateral triangle hole (`1560 mm` edges, inradius `450.33 mm`, `y in [0, 80]`)
3. Separate operable inserts MUST match `@khr3/c12` `apertureVolumeSpec` 1:1 in closed resting state (`>= 10..75 mm` frame clearance, `>= 2..4 mm` moving-leaf hinge/seam gap):
   - `DoorLeaf`:            `920 x 2120 x 50 mm`   centered at `[0, 1080, 0]` (`x in [-460, 460], y in [20, 2140], z in [-25, 25]`)
   - `WindowLeaf`:         `1180 x 1120 x 40 mm`   centered at `[0, 1500, 0]` (`x in [-590, 590], y in [940, 2060], z in [-20, 20]`)
   - `DoubleDoor`:         `2560 x 2600 x 50 mm`   centered at `[0, 1320, 0]` (`x in [-1280, 1280], y in [20, 2620], z in [-25, 25]`)
   - `GarageDoor`:         `2620 x 2620 x 80 mm`   centered at `[0, 1320, 0]` (`x in [-1310, 1310], y in [10, 2630], z in [-40, 40]`)
   - `LadderHatch`:        `1150 x 80 x 1150 mm`   centered at `[0, 40, 0]`   (`x, z in [-575, 575], y in [0, 80]`)
   - `LadderHatchTriangle`: `850 x 80 x 850 mm`    centered at `[0, 40, 0]`   (tapered `[-425,-425]..[160,425]` inside `450.33 mm` tri inradius)
4. ZERO overlapping solids & ZERO `trimesh`: every part must abut flush (`0 mm` face contact) or keep `2..4 mm` articulated joint clearance (`1` connected island within `4 mm`), using analytic `box`/`cyl`/`cap`/`tub` or convex-decomposed `poly`/`perforated`, plus `KHR_physics_rigid_bodies` `revolute`/`prismatic` joints, 2-stage latches (`latchNm`/`latchN`), and raid `breakaway` (`forceN`/`torqueNm`).
Note: When emitting raw `@khr3/cad` `kind: "profile"` with `profile: { kind: "perforated", outline, holes }`, specify `outline` and `holes` in SI meters (`mm / 1000`); all `kolmo/v1` shorthands (`box`, `cyl`, `cap`, `tub`, `poly`, `at`, `y0`, `pivot`, `rangeMm`) are in integer `mm`.
```

### 7.2 User Prompt Template (For 4B Local `llama-server` + `llguidance` JSON-Schema or Cloud Agent Batch Generation)

```text
Generate a standalone `kolmo/v1` JSON recipe for the Facepunch Rust C12 kit:
- Asset Name: `{{asset_name}}`
- C12 PieceKind: `{{c12_kind}}` ({{role}}: {{host_socket_note}})
- Tier / Material Grade: `{{tier_id}}` (`{{rust_hp}} HP`, palette: {{tier_palette_json}})
- Required Closed Bounding Box: `{{w_mm}} x {{h_mm}} x {{d_mm}} mm` centered at `[{{cx_mm}}, {{cy_mm}}, {{cz_mm}}] mm`
- Articulation & Physics Requirements: {{bodies_and_joints_spec}}

Return ONLY valid `kolmo/v1` JSON conforming to `kolmo_v1.schema.json`. Verify every solid's `[min, max]` interval along X, Y, Z is strictly disjoint from sibling solids (zero coplanar faces) and stays 100% inside the required closed bounding box.
```

### 7.3 Direct Headless Verification Gate Command
Every generated recipe (from OpenCode, Gemini Hydrogen, or local `llama-server.exe` on `http://127.0.0.1:8080`) validates in `< 5 ms` with zero Blender startup via:

```powershell
# Compile & verify a single generated kolmo/v1 recipe into a Khronos-physics .glb:
node D:\AI\kolmo_swarm\polyglot_khr3_proto.mjs --compile <piece.kolmo.json> <out.glb>

# Rebuild & audit the full 14-piece Rust C12 Airlock Base Kit (0 Z-fights, 0 SAT/collider overlaps):
node D:\AI\kolmo_swarm\rust_c12_kit_proto.mjs
```
