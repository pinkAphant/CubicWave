# Step 20 Master Plan — C12 Street Closure, Real Parted KHR Vehicles (Pacejka/Engine), `@khr3/launchers` & `hf_fetch` SimReady/Articraft Integration (24 Pieces, 4 Families)

Pure Python + `sand3d` (`bpy 5.2` in `.venv-sand3d`) + `tools/anim.py` + `sand3d/hf_fetch.py`.

> **CRAFT MANDATE (READ FIRST — HARD QUALITY GATE):**
> 1. Extrude every vehicle body shell from a true multi-station 2D side silhouette (`s3d.poly([...])` + `s3d.extrude`) with boolean cylindrical wheel-arch cutouts (`s3d.cut()` overshooting by `>= 4 mm`) and separate `wheel_fl`, `wheel_fr`, `wheel_rl`, `wheel_rr` child nodes seated at `z = wheel_radius_mm`.
> 2. Author every C12 curb, road, and arch curve from `sand3d/curb_kit.py` profiles and exact cyclotomic 12-gon chords (`1500 * math.sqrt(3) = 2598.076211353316 mm`).
> 3. For complex real-world mechanisms (`hf_*` rows), query and compile high-F-score programs from Sandflow's 106k dataset via `sand3d/hf_fetch.py` (`simready`, `articraft`, `cad`, `automate`).

---

## 0. HARD CONSTANTS (LOCKED)

- **Module & Exact Envelope:** `3000 mm` (`3.000 m`) C12 building module; `6000 mm` (`6.000 m`) C12 street module; standard walls/slabs `200 mm` thick; walkthrough doorway clear opening `>= 900 x 2100 mm`; street curb height `150 mm` (`curb_kit.H`), asphalt slab `100 mm`, curb band `500 mm` (`curb_kit.BAND`), chamfer `30 mm` (`curb_kit.CH`).
- **Authored Axes (`sand3d`, integer/exact mm):** `+Z` up, floor bottom at `Z = 0`, `X` centered, **`-Y` is exterior/front** (`sand3d/export_khr.py` applies `Rx(-90)`: `(x, y, z) -> (x, z, -y) / 1000`, mapping authored `-Y` to glTF `+Z` forward/front and authored `+Z` to glTF `+Y` up).
  - **Vehicle Forward Convention:** Because `_gl` maps `(x, y, z) -> (x, z, -y) / 1000` and `@khr3/core` / `EcctrlVehicle` drives `+Z` forward in glTF (`+X` left, `+Y` up, `+Z` forward):
    - Authored **`-Y` is vehicle FRONT bumper**, **`+Y` is vehicle REAR bumper**.
    - Authored **`+X` is Front-Left (`wheel_fl` / `wheel_rl`)**, **`-X` is Front-Right (`wheel_fr` / `wheel_rr`)**.
- **Derived Constants (EXACT):**
  - `ALT_TRI_3M = 1500.0 * math.sqrt(3.0)` (`2598.076 mm` in `queue.json` `dims_mm`)
  - 12-gon chord angles: integer multiples of `30 deg` (`math.radians(30 * k)`).
- **Co-planar / Boolean Rule:** Offset proud trim, lane markings, badges, and frames by `>= 2 mm`; every `s3d.cut()` tool must overshoot cut faces by `>= 2 mm` per side.
- **House Rules:** `at(z=...)` places base at `z`; after `s3d.join()`, place with `at(..., anchor="-X-Z")`; assign `s3d.material(...)` at part birth.
- **Acceptance Tolerances (Numeric):**
  - Authored `s3d.bbox`: `±0.5 mm` against `dims_mm` (ordered `(X, Y, Z)` when `socketType == "wall"`, sorted otherwise)
  - World extents (recomputed from shipped `.glb` bytes): `±0.05 mm`
  - Floor bottom: authored `|Z_min| <= 1e-6`, world `|Y_min| <= 1e-4 m`
  - Triangle count: `tris <= tri_budget`
  - Node transforms: implicit unit scale `[1, 1, 1]` omitted; clean snake_case node names matching program part identifiers; Khronos `glTF-Validator` `Verdict: VALID` (`numErrors == 0`); `PASS all N` exit `0`.

---

## 0.5 Coordinator Preflight (Run ONCE Before Spawning Family Workers)

1. **`sand3d/export_khr.py` is ALREADY wired** for `PIECE_META["node_extras"]` (`{node_name: dict}`) and `PIECE_META["scene_extras"]` (`doc["scenes"][0]["extras"]`) — leave `sand3d/export_khr.py` untouched (`READ-ONLY`).
2. **Append the 24 Step-20 rows below** (or one 6-piece family batch per daily token budget) to `sand3d/queue.json` with `"ok": false`.

---

## 1. Pieces (ONE TABLE — 24 Pieces Across 4 Daily-Token AutoClaw Batches)

| id | out | family | dims_mm | joints | mass_kg | colliderMode | doorframe | socketType | tri_budget | notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `road_corner_6x6` | `R_Corner_6x6.glb` | `c12_road_graph` | `[6000, 6000, 150]` | `[]` | `{}` | `trimesh` | `false` | `road` | `900` | 90-deg swept 12-gon asphalt turn (`z in [0,100]`), outer `R=6000` `curb_kit` 12-gon `150 mm` curb band (`#8f8d88`), 3 chorded yellow center dashes (`no_collider`, `+2 mm`). Mates flush with `S_Corner_12gon_R3`. |
| `road_tjunction_6x6` | `R_TJunction_6x6.glb` | `c12_road_graph` | `[6000, 6000, 150]` | `[]` | `{}` | `box` | `false` | `road` | `700` | 3-way T-intersection: `100 mm` asphalt deck (`#2b2e33`), continuous `500x150 mm` `curb_kit` curb band sealing `+Y` edge, white stop bar & yellow T-dashes (`no_collider`). |
| `road_culdesac_6x6` | `R_CulDeSac_6x6.glb` | `c12_road_graph` | `[6000, 6000, 150]` | `[]` | `{}` | `trimesh` | `false` | `road` | `1000` | 12-gon dead-end turnaround bulb (`R_in=2500`, `R_out=3000` 12-gon `150 mm` curb collar around `+Y, ±X`, open `-Y` `6000 mm` street throat). |
| `sidewalk_tri_island_3m` | `S_TriIsland_3m.glb` | `c12_road_graph` | `[3000, 2598.076, 150]` | `[]` | `{}` | `convexHull` | `false` | `sidewalk_tri` | `500` | C12 equilateral triangle traffic splitter / plaza island (`3000 mm` edges, `1500*sqrt(3)` altitude, `30 mm` top bevel via `s3d.chamfer`, recessed inner flagstone bed). |
| `retain_wall_half_3x1500` | `retain_wall_half_3x1500.glb` | `c12_road_graph` | `[3000, 400, 1500]` | `[]` | `{}` | `box` | `false` | `retaining` | `600` | Half-storey `1500 mm` concrete retaining wall (`s3d.poly` battered cross-section `400 mm` base -> `260 mm` stem + `400 mm` top coping cap, `s3d.cut()` recessed drainage weep pockets). Matches `R_HillSlope_6x6` `1500 mm` rise. |
| `retain_slope_cheek_6x1500` | `retain_slope_cheek_6x1500.glb` | `c12_road_graph` | `[400, 6000, 1600]` | `[]` | `{}` | `convexHull` | `false` | `retaining` | `600` | Sloped retaining wing wall (`400 mm` X width, `6000 mm` Y run rising `100 mm -> 1600 mm` matching `road_hill_slope_6x6` 25% grade) with stepped coping rail. |
| `stairs_spiral_c12_3x3` | `stairs_spiral_c12_3x3.glb` | `c12_cyclotomic_arch` | `[3000, 3000, 3000]` | `[]` | `{}` | `trimesh` | `false` | `stairs` | `1500` | Exact 12-step C12 cyclotomic spiral stair: `R=220 mm` 12-gon center steel column (`Z in [0,3000]`) + 12 `30 deg` extruded wedge treads (`R_in=200, R_out=1420`, `250 mm` rise per step = `3000 mm` storey, `12*30=360 deg`) + outer baluster posts (`R_max=1500`). |
| `balcony_prow_tri_3m` | `balcony_prow_tri_3m.glb` | `c12_cyclotomic_arch` | `[3000, 2598.076, 1100]` | `[]` | `{}` | `trimesh` | `false` | `floor_tri` | `800` | C12 equilateral cantilevered prow balcony (`200 mm` deck slab + `900 mm` steel guardrail along the two angled prow edges; rear `3000 mm` `+Y` wall edge unobstructed). |
| `skylight_prism_tri_3m` | `skylight_prism_tri_3m.glb` | `c12_cyclotomic_arch` | `[3000, 2598.076, 900]` | `[]` | `{}` | `convexHull` | `false` | `roof_tri` | `700` | C12 equilateral roof skylight (`200 mm` hollow aluminum curb frame via `s3d.cut()` + 3-panel sloped clear glass pyramid cap `opacity=0.30` in `no_collider` reaching `Z=900 mm`). |
| `archway_12gon_3x3` | `archway_12gon_3x3.glb` | `c12_cyclotomic_arch` | `[3000, 240, 3000]` | `[]` | `{}` | `box` | `true` | `wall` | `900` | Civic C12 vaulted portal wall (`X in [-1500,+1500]`, `Y in [-140,+100]` so interior `Y_max=+100` passes wall check): `panel_left`/`panel_right` (`600 mm`) + `lintel` (`Z in [2400,3000]`) + 6-chord 12-gon arch intrados spandrels (`no_collider`) leaving `1800x2100+` clear walkthrough. |
| `ss_wall_door_sliding` | `ss_wall_door_sliding_3x3.glb` | `c12_cyclotomic_arch` | `[3000, 240, 3000]` | `["bulkhead_slide"]` | `{"bulkhead_slide": 42.0}` | `box` | `true` | `wall` | `1100` | Pocket-sliding space-station bulkhead wall (`Y in [-140,+100]`): `panel_left`/`panel_right` (`900 mm`) + `lintel` (`Z in [2100,3000]`) + chamfered chalk/orange door leaf (`1240x2100x60 mm`) sliding `+X` `0..1120 mm` into starboard pocket. |
| `roof_hip_corner_3x3` | `roof_hip_corner_3x3.glb` | `c12_cyclotomic_arch` | `[3000, 3000, 1500]` | `[]` | `{}` | `convexHull` | `false` | `roof` | `600` | Exact L-corner / hip roof miter (`3000x3000` base, `1500 mm` ridge apex matching `roof_gable_3x3` `1:1` pitch) carved via `s3d.intersect()` of two orthogonal gable prisms. |
| `veh_hatchback_86` | `veh_hatchback_86.glb` | `khr_vehicles_real` | `[1690, 4180, 1340]` | `["tailgate_hinge"]` | `{"body": 980.0, "tailgate_hinge": 24.0}` | `box` | `false` | `vehicle` | `1800` | AE86 fastback coupe (`WB=2400 mm` at `Y=±1200`, track `1470 mm`, 12-gon tires `R=295 mm, W=195 mm`, `wheel_fl..rr` child nodes in `no_collider`, extruded fastback YZ profile + cut arches + pop-up headlamp pods + hinged liftback `tailgate_hinge` `0..65 deg`). |
| `veh_kei_truck_c12` | `veh_kei_truck_c12.glb` | `khr_vehicles_real` | `[1480, 3395, 1780]` | `["bed_gate_hinge"]` | `{"body": 740.0, "bed_gate_hinge": 16.0}` | `box` | `false` | `vehicle` | `1800` | Japanese C12 Kei Cab-Over Pickup (`WB=1900 mm` at `Y=-950/+950`, tires `R=265 mm, W=155 mm`, cab-over YZ profile + hollow cargo bed `s3d.cut()` + drop-down rear `bed_gate_hinge` `0..90 deg` about `X`). |
| `veh_sedan_taxi` | `veh_sedan_taxi.glb` | `khr_vehicles_real` | `[1760, 4680, 1480]` | `["trunk_hinge"]` | `{"body": 1340.0, "trunk_hinge": 22.0}` | `box` | `false` | `vehicle` | `1800` | 90s Crown Comfort / Y2K City Taxi (`WB=2680 mm` at `Y=±1340`, tires `R=315 mm, W=205 mm`, 3-box notchback YZ extrusion + glowing roof taxi lantern `emission=1.0` reaching `Z=1480 mm` + hinged `trunk_hinge` `0..70 deg`). |
| `veh_box_van_delivery` | `veh_box_van_delivery.glb` | `khr_vehicles_real` | `[1880, 4950, 2400]` | `["shutter_roll_up"]` | `{"body": 1850.0, "shutter_roll_up": 38.0}` | `box` | `false` | `vehicle` | `1800` | C12 Step-Van / Parcel Delivery Truck (`WB=2800 mm` at `Y=-1450/+1350`, tires `R=355 mm, W=215 mm`, walk-in cargo box `s3d.cut()` interior + rear `shutter_roll_up` prismatic `Z` `0..1150 mm`). |
| `veh_forklift_warehouse` | `veh_forklift_warehouse.glb` | `khr_vehicles_real` | `[1160, 2520, 2120]` | `["fork_lift"]` | `{"body": 2450.0, "fork_lift": 85.0}` | `box` | `false` | `vehicle` | `1600` | Counterbalance Warehouse Forklift (`WB=1400 mm`, front drive `R=270 mm`, rear steer `R=215 mm`, ROPS overhead cage + twin steel forks `fork_lift` prismatic `Z` `0..1200 mm`). |
| `veh_scooter_delivery` | `veh_scooter_delivery.glb` | `khr_vehicles_real` | `[720, 1840, 1120]` | `["box_lid_hinge"]` | `{"body": 115.0, "box_lid_hinge": 4.5}` | `box` | `false` | `vehicle` | `1400` | 2-Wheel Step-Through Delivery Scooter (`wheel_fl` at `Y=-640`, `wheel_rl` at `Y=+640`, `R=225 mm, W=100 mm`, leg-shield fairing YZ extrusion + rear insulated food box `box_lid_hinge` `0..85 deg`). |
| `launcher_tshirt_cannon` | `launcher_tshirt_cannon.glb` | `khr_launchers_and_hf` | `[200, 820, 340]` | `["breech_slide"]` | `{"body": 4.2, "breech_slide": 0.7}` | `box` | `false` | `hand_grip` | `1200` | Pneumatic Stadium T-Shirt Air Cannon: twin under-slung CO2 cylinders (`12-gon`), `90 mm` anodized blue aluminum barrel (`s3d.cut()` hollow bore), display stand at `Z=0`, `breech_slide` prismatic `Y` `0..120 mm`, full `launcherSpec` (`ammoId: "tshirt_roll"`). |
| `launcher_foam_blaster` | `launcher_foam_blaster.glb` | `khr_launchers_and_hf` | `[140, 680, 290]` | `["prime_slide"]` | `{"body": 1.6, "prime_slide": 0.35}` | `box` | `false` | `hand_grip` | `1200` | High-visibility neon-orange/teal spring-piston Foam Dart Blaster: 6-chamber revolving cylinder drum, top tactical rail, cradle stand at `Z=0`, top `prime_slide` prismatic `Y` `0..95 mm`, `launcherSpec` (`ammoId: "foam_dart"`). |
| `launcher_plunger_bow` | `launcher_plunger_bow.glb` | `khr_launchers_and_hf` | `[640, 740, 280]` | `["string_draw"]` | `{"body": 2.4, "string_draw": 0.45}` | `box` | `false` | `hand_grip` | `1200` | Cartoon-Physics Suction-Cup Plunger Crossbow: laminated recurve prod (`s3d.poly` XY sweep `640 mm` span), pine stock + foot stirrup on cradle `Z=0`, sliding rubber-cup plunger bolt carriage `string_draw` prismatic `Y` `0..220 mm`, `launcherSpec` (`ammoId: "suction_plunger"`). |
| `launcher_tennis_mortar` | `launcher_tennis_mortar.glb` | `khr_launchers_and_hf` | `[360, 580, 620]` | `["hopper_gate"]` | `{"body": 6.8, "hopper_gate": 0.8}` | `box` | `false` | `hand_grip` | `1200` | Twin-Flywheel Tennis Ball Pitcher / Mortar: tripod/bipod base (`Z=0`), optic-yellow ball hopper (`12-gon`), `75 mm` hollow launch chute angled forward `-Y`, `hopper_gate` prismatic `X` `0..80 mm`, `launcherSpec` (`ammoId: "tennis_ball"`). |
| `prop_claw_machine_crouton` | `prop_claw_machine_crouton.glb` | `khr_launchers_and_hf` | `[900, 900, 2000]` | `["prize_flap"]` | `{"body": 135.0, "prize_flap": 3.5}` | `box` | `false` | `prop` | `1600` | Y2K Arcade Kimi Claw ("Crouton") Prize Cabinet: first search `hf_fetch.py` (`simready`/`articraft`) for arcade/vending reference or author crisp sheet-metal cabinet (`s3d.cut()` prize bay, clear glass `no_collider`, XY overhead gantry + 3-prong claw + 8-legged Waterbear plush inside, `prize_flap` revolute `X` `0..70 deg`). |
| `prop_turnstile_transit` | `prop_turnstile_transit.glb` | `khr_launchers_and_hf` | `[900, 1200, 1050]` | `["paddle_left", "paddle_right"]` | `{"body": 68.0, "paddle_left": 4.0, "paddle_right": 4.0}` | `box` | `true` | `door` | `1200` | C12 Metro Fare Gate (`panel_left`/`panel_right` brushed-steel pedestals `220 mm` wide leaving `460 mm` aisle; check `hf_fetch.py search gate --dataset articraft` first) + glowing teal IC-card pad (`no_collider`) + twin crimson acrylic paddles (`0..90 deg` outward). |

---

## 2. Real Vehicle Physics Contract (`khr_vehicles_real` — Pacejka / Suspension / Engine / AABB)

Every piece in `khr_vehicles_real` declares `"dynamic_root": True`, `"root_node": "body"`, lists `"wheel_fl"`, `"wheel_fr"`, `"wheel_rl"`, `"wheel_rr"` (or `"wheel_fl"`, `"wheel_rl"` for the 2-wheel scooter) in `PIECE_META["no_collider"]` so `@pinkaphant/ecctrl` shape-casts the wheels cleanly against the ground, and populates `PIECE_META["node_extras"]` + `PIECE_META["scene_extras"]` from real vehicle engineering numbers:

| piece_id | mass (kg) | wheelbase / track (mm) | wheel `radius` / `width` (m) | `travel` / `sag` (m) | Pacejka peak `tireGripFactor` | `engineHorsepower` / `engineMaxRPM` | `drive` | `gearRatios` | `driverSeat` `[x, y, z]` (glTF m) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `veh_hatchback_86` | `980` | `2400 / 1355` | `0.295 / 0.195` | `0.19 / 0.065` | `1.58` (street sport radial) | `130 / 7600` | RWD (`rl,rr`) | `[3.587, 2.022, 1.384, 1.000, 0.861]` (`FD: 4.30`) | `[-0.34, 0.54, -0.10]` |
| `veh_kei_truck_c12` | `740` | `1900 / 1295` | `0.265 / 0.155` | `0.17 / 0.060` | `1.38` (light utility ply) | `64 / 6800` | AWD (`fl..rr`) | `[4.310, 2.520, 1.660, 1.190, 0.880]` (`FD: 5.12`) | `[-0.31, 0.88, 0.92]` |
| `veh_sedan_taxi` | `1340` | `2680 / 1490` | `0.315 / 0.205` | `0.22 / 0.085` | `1.45` (touring comfort) | `155 / 6000` | RWD (`rl,rr`) | `[3.830, 2.360, 1.520, 1.000]` (`FD: 3.91`) | `[-0.37, 0.62, 0.05]` |
| `veh_box_van_delivery` | `1850` | `2800 / 1590` | `0.355 / 0.215` | `0.24 / 0.095` | `1.32` (commercial LT) | `175 / 4400` | RWD (`rl,rr`) | `[4.780, 2.610, 1.520, 1.000, 0.780]` (`FD: 4.10`) | `[-0.42, 1.08, 1.25]` |
| `veh_forklift_warehouse` | `2450` | `1400 / 960` | `F:0.270 R:0.215 / 0.180` | `0.10 / 0.030` | `1.65` (solid warehouse rubber) | `58 / 2800` | FWD (`fl,fr`), **rear steer (`rl,rr`)** | `[6.80, 3.40]` (`FD: 1.0`) | `[0.00, 1.06, -0.15]` |
| `veh_scooter_delivery` | `115` | `1280 / 0` | `0.225 / 0.100` | `0.12 / 0.040` | `1.52` (scooter compound) | `14 / 8500` | RWD (`rl`) | `[2.60, 1.45, 0.95]` (`FD: 7.20`) | `[0.00, 0.76, -0.12]` |

Required per-wheel `node_extras[wheel_id]` shape (consumed directly by `@khr3/core` `loadKhrGlb` + `@pinkaphant/ecctrl`):
```python
"ecctrlWheel": {
    "radius": 0.295,
    "width": 0.195,
    "travel": 0.19,
    "sag": 0.065,
    "steer": wheel_id in ("wheel_fl", "wheel_fr"),  # (rear steer on forklift!)
    "drive": is_driven,
    "brake": True,
    "driveTorqueWeight": 0.5,  # sums to 1.0 across driven wheels
    "tireGripFactor": 1.58,
    "wheelDensity": 180,
    "maxBrakeTorque": round(mass_kg * 2.6),
}
```
And `scene_extras`:
```python
"scene_extras": {
    "tune": {
        "engineHorsepower": 130,
        "engineMaxRPM": 7600,
        "gearRatios": [3.587, 2.022, 1.384, 1.000, 0.861],
        "finalDriveRatio": 4.30,
        "transmissionMode": "auto",
        "shiftUpRPM": 6800,
        "shiftDownRPM": 2800,
        "maxSteerAngle": 0.54,
        "steerRate": 4.6,
    },
    "ikSockets": {"driverSeat": [-0.34, 0.54, -0.10]},
}
```

---

## 3. Physics Joints Table

Open = pose value at range max. Revolute drive pinned `180.0 / 18.0`; prismatic drive mass-derived in `export_khr.py`.

| piece_id | joint_name | kind | axis (sand3d) | range | anchor (`on=...`) | mass_kg |
| --- | --- | --- | --- | --- | --- | --- |
| `ss_wall_door_sliding` | `bulkhead_slide` | `prismatic` | `X` | `0..1120 mm` | `s3d.bbox(panel_right, "-X-Z")` | `42.0` |
| `veh_hatchback_86` | `tailgate_hinge` | `revolute` | `X` | `0..65 deg` | `s3d.bbox(body, "+Y+Z")` | `24.0` |
| `veh_kei_truck_c12` | `bed_gate_hinge` | `revolute` | `X` | `0..90 deg` | `s3d.bbox(body, "+Y")` | `16.0` |
| `veh_sedan_taxi` | `trunk_hinge` | `revolute` | `X` | `0..70 deg` | `s3d.bbox(body, "+Y+Z")` | `22.0` |
| `veh_box_van_delivery` | `shutter_roll_up` | `prismatic` | `Z` | `0..1150 mm` | `s3d.bbox(body, "+Y-Z")` | `38.0` |
| `veh_forklift_warehouse` | `fork_lift` | `prismatic` | `Z` | `0..1200 mm` | `s3d.bbox(body, "-Y-Z")` | `85.0` |
| `veh_scooter_delivery` | `box_lid_hinge` | `revolute` | `X` | `0..85 deg` | `s3d.bbox(body, "+Y+Z")` | `4.5` |
| `launcher_tshirt_cannon` | `breech_slide` | `prismatic` | `Y` | `0..120 mm` | `s3d.bbox(body, "-Y")` | `0.7` |
| `launcher_foam_blaster` | `prime_slide` | `prismatic` | `Y` | `0..95 mm` | `s3d.bbox(body, "+Z")` | `0.35` |
| `launcher_plunger_bow` | `string_draw` | `prismatic` | `Y` | `0..220 mm` | `s3d.bbox(body, "+Z")` | `0.45` |
| `launcher_tennis_mortar` | `hopper_gate` | `prismatic` | `X` | `0..80 mm` | `s3d.bbox(body, "+Z")` | `0.8` |
| `prop_claw_machine_crouton` | `prize_flap` | `revolute` | `X` | `0..70 deg` | `s3d.bbox(body, "-Y-Z")` | `3.5` |
| `prop_turnstile_transit` | `paddle_left` | `revolute` | `Z` | `0..90 deg` | `s3d.bbox(panel_left, "+X-Z")` | `4.0` |
| `prop_turnstile_transit` | `paddle_right` | `revolute` | `Z` | `-90..0 deg` | `s3d.bbox(panel_right, "-X-Z")` | `4.0` |

---

## 4. Files & Ownership (EXPLICIT & COLD)

- **Coordinator ONLY:** Apply Section 0.5 `export_khr.py` `node_extras`/`scene_extras` hook + append 24 rows to `sand3d/queue.json`, run full gate (`287/287` = `263 + 24`), render previews (`render_previews.py`), update `out_sand3d/manifest.json`, `ASSETS.md`, `README.md`, `git commit` & `git push`.
- **4 Specialist AutoClaw Workers (`c12_road_graph`, `c12_cyclotomic_arch`, `khr_vehicles_real`, `khr_launchers_and_hf`):**
  - **WRITE:** `sand3d/programs/<your assigned ids>.py` ONLY.
  - **READ-ONLY:** `tools/**`, `sand3d/curb_kit.py`, `sand3d/export_khr.py`, `sand3d/build_and_check.py`, `sand3d/hf_fetch.py`, `sand3d/queue.json`, `docs/**`, `prompts/**`, `README.md`, `ASSETS.md`. Coordinator owns all `git` operations.
- **Worker single-piece gate:**
  `.venv-sand3d/bin/python sand3d/build_and_check.py --only <id1>,<id2>,...`

---

## 5. Style Bar (Exemplar Reference)

- **EXEMPLARS:** `sand3d/curb_kit.py`, `sand3d/programs/sidewalk_corner_r3.py`, `sand3d/programs/launcher_potato_cannon.py` — true `s3d.poly` cross-section extrusions, exact 12-gon cyclotomic radii (`30 deg` increments, `1500 * math.sqrt(3) = 2598.076211353316 mm`), hollow `s3d.cut()` bores, cargo beds, and wheel-arches, separate named wheel nodes (`wheel_fl..rr`) with real SI `ecctrlWheel` + Pacejka `tireGripFactor`, unobstructed doorway walkthrough cores (`|x| < 0.35 m, y in [0.10, 1.90] m`) via per-member `panel_left`/`panel_right`/`lintel` colliders, and `hf_fetch.py` dataset grounding.

---

## 6. Done Means & Decision Rights

- **Worker done means:** `--only <your ids>` exits `0` with `PASS all N`, Khronos `glTF-Validator` `VALID` (`0` errors), every `khr_vehicles_real` `.glb` contains child nodes `wheel_fl..rr` with `extras.ecctrlWheel` + `scenes[0].extras.tune`, and worker reports `<id>: PASS (nodes/colliders/pjoints/mass/tris)`.
- **Coordinator done means:** Full suite (`287/287`) green + Khronos `VALID`, `preview/s3d_*.png` rendered, `manifest.json` + `ASSETS.md` + `README.md` updated, committed, and pushed.
- **Decision rights:** Coordinator owns `export_khr.py` `node_extras`/`scene_extras` wiring and `queue.json` rows; user approves any change to Section 0 constants, vehicle physics schema, or piece roster.
