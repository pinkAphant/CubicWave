"""car_2door_trunk_4450mm - Kolmo car-2door-trunk coupe ported to sand3d.

Built from exact integer mm dimensions matching Kolmo archetype car-2door-trunk
(vehicleSpecs.ts). Body is a simple box carved to shape with wheel arches,
windows, and closures.

Dims: 4450 x 1780 x 1380 mm (L x W x H)
Wheels: 12-gon pucks, r=360mm, w=240mm, seated at Z=0

Authored in sand3d mm Z-up:
  - Nose at -Y, Tail at +Y
  - Width along X (+X left, -X right)
  - Height along Z (floor at Z = 0)

No people. Vehicles only.
"""
import math
import sand3d as s3d

# ---- Exact dims (m -> mm) ----
L = 4450           # lengthM
W = 1780           # widthM
HALF_W = W // 2    # 890
WR = 360           # wheelRadius
WW = 240           # wheelWidth
HOOD = 1240        # hoodLenM
CAB = 2160         # cabLenM
REAR = 1050        # rearLenM

WINDSHIELD = 54    # deg
BACKLIGHT = 52     # deg
TUMBLEHOME = 13    # deg

HALF_L = L // 2            # 2225
Z_FRONT = -HALF_L          # -2225 (nose)
Z_COWL = Z_FRONT + HOOD    # -985
Z_CAB_BACK = Z_COWL + CAB  # +1175
Z_REAR = HALF_L            # +2225 (tail)
Z_DOOR_REAR = Z_COWL + round(CAB * 0.62)  # +354
Z_TAIL_CORNER = min(Z_REAR - 50, max(Z_CAB_BACK + 30, Z_REAR - 220))  # +2005

CHASSIS_BOTTOM = 240      # chassisBottomY
BELTLINE = 860            # beltlineY
ROOF = 1260               # roofY (test: 1380 - 120)

AXLE_F = -1360            # front axle (towards nose)
AXLE_R = +1340            # rear axle (towards tail)

BODY = ("painted_metal", "#2B2B2B")
TRIM = ("plastic", "#1E2229")
TIRE_MAT = ("rubber", "#242830")


def _arch_poly_2d(radius, z_drop):
    pts = [(-radius, -z_drop), (radius, -z_drop)]
    for k in range(7):
        ang = math.radians(12 + k * 26)
        pts.append((round(radius * math.cos(ang), 1), round(radius * math.sin(ang), 1)))
    return s3d.poly(pts)


def _wheel_arch_solids(cfg, extra_r=0, depth=440):
    wr = cfg["wheel_r"]
    ar = wr + cfg["arch_clearance"] + extra_r
    ax_f = cfg["axle_y_front"]
    ax_r = cfg["axle_y_rear"]
    hw = cfg["half_w"]
    prof = _arch_poly_2d(ar, wr + 60)
    solids = []
    tag_prefix = "tub_shield" if extra_r > 0 else "arch_cut"
    x_in = hw - depth + 40
    for tag, sx, wy in (("fl", 1, ax_f), ("fr", -1, ax_f), ("rl", 1, ax_r), ("rr", -1, ax_r)):
        c = s3d.extrude(f"{tag_prefix}_{tag}", prof, depth)
        c = s3d.at(c, x=sx * x_in, y=wy, z=wr, rx=90, rz=90 if sx > 0 else -90)
        solids.append(c)
    return solids


def _build_segmented_wheel(tag, side, wy, cfg):
    wr = cfg["wheel_r"]
    ww = cfg["wheel_w"]
    tx = cfg["track_x"]
    rim_r = int(wr * 0.60)

    wheel_prof = [
        (0, 18),
        (wr - 20, 0),
        (wr, 22),
        (wr, ww - 22),
        (wr - 20, ww),
        (rim_r, ww - 14),
        (0, ww - 14),
    ]
    with s3d.facets(12):
        wheel = s3d.revolve(tag, wheel_prof)
    with s3d.facets(5):
        dish_cut = s3d.at(s3d.cylinder(f"{tag}_dish", rim_r * 2 - 28, 28), z=ww - 34)
    wheel = s3d.material(s3d.cut(wheel, dish_cut), *TIRE_MAT)

    cx = side * tx
    x_inner = cx - side * (ww // 2)
    ry = 90 if side > 0 else -90
    return s3d.at(wheel, x=x_inner, y=wy, z=wr, ry=ry)


def _rename(ob, name):
    twin = s3d.copy(ob, name=name)
    s3d.delete(ob)
    return twin


def _frame_at(body, x, y, z):
    f = s3d.bbox(body, "+Z")
    ox, oy, oz = f.origin.x, f.origin.y, f.origin.z
    return f.move(x=x - ox, y=y - oy, z=z - oz)


def _extrude_yz(name, yz_pts, width, x_center=0):
    ob = s3d.extrude(name, s3d.poly(yz_pts), width, both=True)
    return s3d.at(ob, x=x_center, rx=90, rz=90)


def _raked_slab_cutter(name, y0, z0, y1, z1, width, depth=260):
    dy, dz = y1 - y0, z1 - z0
    length = math.hypot(dy, dz)
    nx, nz = -dz / length, dy / length
    d_in, d_out = depth * 0.65, depth * 0.55
    yz = [
        (y0 - nx * d_in, z0 - nz * d_in),
        (y1 - nx * d_in, z1 - nz * d_in),
        (y1 + nx * d_out, z1 + nz * d_out),
        (y0 + nx * d_out, z0 + nz * d_out),
    ]
    return _extrude_yz(name, yz, width)


def build():
    s3d.facets(16)
    hw = HALF_W

    cfg = {
        "id": "car_2door_trunk_4450mm",
        "half_w": hw,
        "wheel_r": WR,
        "wheel_w": WW,
        "arch_clearance": 22,
        "axle_y_front": AXLE_F,
        "axle_y_rear": AXLE_R,
        "track_x": HALF_W - WW // 2,
        "wall_t": 36,
        "y_nose": Z_FRONT,
        "y_tail": Z_REAR,
        "z_top": ROOF,
    }

    # ===== 1. Body box: exact L x W x H =====
    body_box = s3d.material(
        s3d.box("body_box", 2 * hw, L, ROOF),
        *BODY,
    )

    # ===== 2. Cut wheel arches =====
    body_box = s3d.cut(body_box, *_wheel_arch_solids(cfg, extra_r=0, depth=WW + 150))

    # ===== 3. Cut windshield (raked slab) =====
    ws = _raked_slab_cutter("cut_ws", Z_ROOF_FRONT := Z_COWL - 300, ROOF,
                            Z_COWL, BELTLINE + 80, 2 * hw + 120)
    body_box = s3d.cut(body_box, ws)

    # ===== 4. Cut side windows =====
    sw_yz = [
        (Z_DOOR_REAR, CHASSIS_BOTTOM + 40),
        (Z_COWL - 80, CHASSIS_BOTTOM + 40),
        (Z_COWL - 80, ROOF - 60),
        (Z_DOOR_REAR, ROOF - 60),
    ]
    body_box = s3d.cut(body_box,
        _extrude_yz("cut_side_win_fl", sw_yz, 2 * hw + 120, x_center=HALF_W - 100))
    body_box = s3d.cut(body_box,
        _extrude_yz("cut_side_win_fr", sw_yz, 2 * hw + 120, x_center=-(HALF_W - 100)))

    # ===== 5. Cut rear window =====
    body_box = s3d.cut(body_box,
        _raked_slab_cutter("cut_rw", Z_ROOF_REAR := Z_CAB_BACK + 250, ROOF,
                           Z_TAIL_CORNER, BELTLINE + 40, 2 * hw + 80))

    # ===== 6. Shell the body (hollow it out) =====
    # Cut an inner box from the body to create a hollow shell
    inner = s3d.material(
        s3d.at(s3d.box("inner_cut", 2 * hw - 72, L - 72, ROOF - 36),
               y=0, z=(ROOF - 36) / 2),
        *BODY,
    )
    body = s3d.material(_rename(s3d.cut(body_box, inner), "body"), *BODY)

    # ===== 7. Closures as separate jointed parts =====
    # Hood
    hood = s3d.material(
        s3d.at(s3d.box("hood", 2 * hw - 200, HOOD - 100, 180),
               y=Z_FRONT + HOOD / 2 - 60, z=BELTLINE + 60),
        *BODY,
    )
    hood_grp = s3d.group("hood_grp", hood)

    # Doors
    door_grps = {}
    for tag, sx in (("door_fl", 1), ("door_fr", -1)):
        door_w = 120
        door_d = Z_COWL - Z_DOOR_REAR - 40
        door_h = ROOF - BELTLINE - 100
        door = s3d.material(
            s3d.at(s3d.box(f"{tag}_skin", door_w, door_d, door_h),
                   x=sx * (HALF_W - 100), y=(Z_DOOR_REAR + Z_COWL) / 2, z=BELTLINE + door_h / 2),
            *BODY,
        )
        door_frame = s3d.material(
            s3d.at(s3d.box(f"{tag}_frame", door_w + 20, door_d + 20, door_h + 20),
                   x=sx * (HALF_W - 100), y=(Z_DOOR_REAR + Z_COWL) / 2, z=BELTLINE + door_h / 2 - 10),
            *TRIM,
        )
        door_glass = s3d.material(
            s3d.at(s3d.box(f"{tag}_glass", door_w - 40, door_d - 40, door_h - 80),
                   x=sx * (HALF_W - 100), y=(Z_DOOR_REAR + Z_COWL) / 2, z=BELTLINE + door_h / 2),
            "glass", color="#2B4257", opacity=0.45,
        )
        door_grps[tag] = s3d.group(f"{tag}_grp", door, door_frame, door_glass)

    # Trunk
    trunk = s3d.material(
        s3d.at(s3d.box("trunk", 2 * hw - 200, Z_REAR - Z_CAB_BACK - 100, 160),
               y=Z_CAB_BACK + (Z_REAR - Z_CAB_BACK) / 2 - 60, z=BELTLINE + 40),
        *BODY,
    )
    trunk_grp = s3d.group("trunk_grp", trunk)

    # ===== 8. Joints =====
    s3d.joint("hood", hood_grp,
              on=_frame_at(body, 0, BELTLINE + 100, Z_COWL),
              axis="-X", range=(0, 55))

    s3d.joint("door_fl", door_grps["door_fl"],
              on=_frame_at(body, HALF_W - 100, BELTLINE + 200, (Z_DOOR_REAR + Z_COWL) / 2),
              axis="-Z", range=(0, 70))

    s3d.joint("door_fr", door_grps["door_fr"],
              on=_frame_at(body, -(HALF_W - 100), BELTLINE + 200, (Z_DOOR_REAR + Z_COWL) / 2),
              axis="+Z", range=(0, 70))

    s3d.joint("trunk", trunk_grp,
              on=_frame_at(body, 0, BELTLINE + 100, Z_CAB_BACK),
              axis="X", range=(0, 45))

    # ===== 9. Wheels =====
    wheels = [
        _build_segmented_wheel("wheel_fl", 1, AXLE_F, cfg),
        _build_segmented_wheel("wheel_fr", -1, AXLE_F, cfg),
        _build_segmented_wheel("wheel_rl", 1, AXLE_R, cfg),
        _build_segmented_wheel("wheel_rr", -1, AXLE_R, cfg),
    ]

    return s3d.assembly(
        "car_2door_trunk_4450mm",
        body, hood_grp, door_grps["door_fl"], door_grps["door_fr"], trunk_grp,
        *wheels,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/car_2door_trunk_4450mm.glb")
