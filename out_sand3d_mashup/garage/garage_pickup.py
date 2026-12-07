"""Kolmogorov 2-door utility pickup truck: 1780 x 4550 x 1520 mm.

Authored in sand3d mm Z-up with nose at -Y (-2275) and tail at +Y (+2275),
seated on tire contact at Z = 0. Matches pickup.ts proportions with open recessed
cargo bed tub, upright cab backlight, chrome step bumpers, tow mirrors, and steelies.
"""
import sand3d as s3d

BODY_PAINT = ("painted_metal", "#EA580C")
BED_LINER = ("plastic", "#1B1E23")
TRIM_DARK = ("plastic", "#23272E")
WELL_DARK = ("plastic", "#0E1013")
CHROME = ("chrome", "#D2D8E0")
STEELIE = ("painted_metal", "#252930")
GLASS = ("glass", "#283C4F")
HEADLAMP = ("light", "#EEF4FA")
AMBER = ("light", "#E88B1C")
TAILLAMP = ("light", "#C42222")
TIRE = ("rubber", "#1B1E22")

WHEEL_D = 720
WHEEL_R = WHEEL_D // 2
WHEEL_W = 240
AXLE_Y_FRONT = -1460
AXLE_Y_REAR = 1360
TRACK_X = 765


def _hull_section(w_bot: int, w_waist: int, w_top: int, z_bot: int, z_waist: int, z_top: int):
    hb, hw, ht = w_bot // 2, w_waist // 2, w_top // 2
    return s3d.poly([
        (-hb, z_bot), (hb, z_bot), (hw, z_waist),
        (ht, z_top), (-ht, z_top), (-hw, z_waist),
    ])


def _make_wheel(tag: str, side: int, wy: int):
    cx = side * TRACK_X
    ry = 90 if side > 0 else -90
    x_in = cx - side * (WHEEL_W // 2)

    tire_main = s3d.at(s3d.material(s3d.cylinder(f"{tag}_tire", WHEEL_D, WHEEL_W - 26), *TIRE), x=x_in + side * 13, y=wy, z=WHEEL_R, ry=ry)
    sh_in = s3d.at(s3d.material(s3d.cylinder(f"{tag}_shin", WHEEL_D - 48, 13), *TIRE), x=x_in, y=wy, z=WHEEL_R, ry=ry)
    sh_out = s3d.at(s3d.material(s3d.cylinder(f"{tag}_shout", WHEEL_D - 48, 13), *TIRE), x=x_in + side * (WHEEL_W - 13), y=wy, z=WHEEL_R, ry=ry)
    rim = s3d.at(s3d.material(s3d.cylinder(f"{tag}_steelie", 435, 16), *STEELIE), x=x_in + side * (WHEEL_W - 12), y=wy, z=WHEEL_R, ry=ry)
    cap = s3d.at(s3d.material(s3d.cylinder(f"{tag}_hubcap", 180, 18), *CHROME), x=x_in + side * (WHEEL_W + 4), y=wy, z=WHEEL_R, ry=ry)
    return s3d.group(tag, tire_main, sh_in, sh_out, rim, cap)


def build():
    s3d.facets(16)
    parts = []

    # 1. Station-lofted pickup lower body (y = -2210 .. +2210)
    stations = [
        (-2210, _hull_section(1540, 1680, 1580, 355, 620, 825)),
        (-1860, _hull_section(1660, 1770, 1680, 320, 650, 885)),
        (-1460, _hull_section(1690, 1780, 1710, 320, 660, 915)),
        (-955,  _hull_section(1690, 1780, 1720, 320, 665, 920)),
        (565,   _hull_section(1690, 1780, 1720, 320, 665, 920)),
        (1360,  _hull_section(1690, 1780, 1720, 320, 665, 920)),
        (2210,  _hull_section(1630, 1740, 1680, 350, 660, 915)),
    ]
    hull = s3d.material(s3d.loft("pickup_hull", *[s3d.at(s, y=yv, z=0, rx=90) for yv, s in stations]), *BODY_PAINT)

    # Cut open cargo bed tub (y = 635 .. 2135, x = -740 .. +740, z = 440 .. 1000)
    bed_cut = s3d.at(s3d.box("bed_void", 1480, 1500, 560), y=1385, z=440)
    hull = s3d.cut(hull, bed_cut)

    # Cut 4 wheel arches + add dark liners
    arch_prof = s3d.poly([(-420, -240), (420, -240), (420, 65), (275, 395), (-275, 395), (-420, 65)])
    liner_prof = s3d.poly([(-406, -140), (406, -140), (406, 56), (262, 380), (-262, 380), (-406, 56)])
    cutters, liners = [], []
    for tag, sx, wy in (("fl", 1, AXLE_Y_FRONT), ("fr", -1, AXLE_Y_FRONT), ("rl", 1, AXLE_Y_REAR), ("rr", -1, AXLE_Y_REAR)):
        cutters.append(s3d.at(s3d.extrude(f"arch_cut_{tag}", arch_prof, 350), x=sx * 590, y=wy, z=WHEEL_R, rx=90, rz=90 if sx > 0 else -90))
        ln = s3d.material(s3d.extrude(f"well_liner_{tag}", liner_prof, 24), *WELL_DARK)
        liners.append(s3d.at(ln, x=sx * 590, y=wy, z=WHEEL_R, rx=90, rz=90 if sx > 0 else -90))
    hull = s3d.cut(hull, *cutters)
    parts.append(hull)
    parts.append(s3d.group("wheel_wells", *liners))

    # Bed liner floor + inner bed wheelhouse humps + bed rail caps
    bed_parts = []
    bed_floor = s3d.material(s3d.at(s3d.box("bed_floor", 1470, 1490, 26), y=1385, z=430), *BED_LINER)
    bed_front = s3d.material(s3d.at(s3d.box("bed_bulkhead", 1470, 24, 465), y=646, z=445), *BED_LINER)
    bed_parts.extend([bed_floor, bed_front])
    for k, sx in enumerate((1, -1)):
        rail = s3d.material(s3d.at(s3d.box(f"bed_rail_cap_{k}", 115, 1560, 24), x=sx * 795, y=1385, z=918), *TRIM_DARK)
        hump = s3d.material(s3d.at(s3d.box(f"bed_wheel_hump_{k}", 190, 740, 220), x=sx * 640, y=AXLE_Y_REAR, z=455), *BED_LINER)
        bed_parts.extend([rail, hump])
    parts.append(s3d.group("cargo_bed", *bed_parts))

    # 2. 2-door upright pickup cab greenhouse (y = -955 .. +565, z = 920 .. 1520)
    side_cab = s3d.at(
        s3d.extrude("cab_side", s3d.poly([(-955, 0), (565, 0), (420, 600), (-485, 600)]), 1720, both=True),
        z=920, rx=90, rz=90,
    )
    front_cab = s3d.at(
        s3d.extrude("cab_front", s3d.poly([(-845, 0), (845, 0), (695, 600), (-695, 600)]), 1800, both=True),
        y=-200, z=920, rx=90,
    )
    cab_shell = s3d.material(s3d.intersect(side_cab, front_cab), *BODY_PAINT)

    wf_cut = s3d.at(s3d.extrude("wcut_f", s3d.poly([(-825, 42), (380, 42), (320, 530), (-425, 530)]), 1860, both=True), z=920, rx=90, rz=90)
    ws_cut = s3d.at(s3d.extrude("wcut_ws", s3d.poly([(-720, 42), (720, 42), (600, 530), (-600, 530)]), 1800, both=True), y=-200, z=920, rx=90)
    cab_frame = s3d.cut(cab_shell, wf_cut, ws_cut)

    g_side = s3d.at(s3d.extrude("glass_side", s3d.poly([(-928, 20), (538, 20), (400, 566), (-462, 566)]), 1680, both=True), z=920, rx=90, rz=90)
    g_front = s3d.at(s3d.extrude("glass_front", s3d.poly([(-820, 20), (820, 20), (672, 566), (-672, 566)]), 1740, both=True), y=-200, z=920, rx=90)
    glass_core = s3d.material(s3d.intersect(g_side, g_front), *GLASS)
    parts.extend([cab_frame, glass_core])

    # 3. Chrome front & rear step bumpers (Y = -2275 .. +2275), tow mirrors, handles, exhaust
    trim = []
    f_bmp = s3d.material(s3d.at(s3d.box("front_bumper", 1720, 140, 180), y=-2205, z=340), *CHROME)
    r_bmp = s3d.material(s3d.at(s3d.box("rear_step_bumper", 1740, 150, 185), y=2200, z=350), *CHROME)
    r_pad = s3d.material(s3d.at(s3d.box("rear_step_pad", 720, 120, 24), y=2210, z=535), *TRIM_DARK)
    tg_handle = s3d.material(s3d.at(s3d.box("tailgate_handle", 180, 28, 52), y=2218, z=815), *TRIM_DARK)
    trim.extend([f_bmp, r_bmp, r_pad, tg_handle])

    for k, sx in enumerate((1, -1)):
        arm_t = s3d.material(s3d.at(s3d.box(f"tow_arm_top_{k}", 90, 26, 20), x=sx * 855, y=-700, z=1080), *TRIM_DARK)
        arm_b = s3d.material(s3d.at(s3d.box(f"tow_arm_bot_{k}", 90, 26, 20), x=sx * 855, y=-700, z=950), *TRIM_DARK)
        head = s3d.material(s3d.at(s3d.box(f"tow_mirror_{k}", 42, 72, 190), x=sx * 905, y=-690, z=925), *TRIM_DARK)
        dh = s3d.material(s3d.at(s3d.box(f"handle_{k}", 18, 125, 32), x=sx * 858, y=160, z=810), *TRIM_DARK)
        trim.extend([arm_t, arm_b, head, dh])

    exh = s3d.material(s3d.at(s3d.cylinder("exhaust_pipe", 74, 170), x=560, y=2120, z=310, rx=90), *CHROME)
    trim.append(exh)
    parts.append(s3d.group("bumpers_and_trim", *trim))

    # 4. Truck grille, stacked rectangular headlamps, vertical tailgate lamps
    fascia = []
    g_frame = s3d.material(s3d.at(s3d.box("grille_surround", 860, 38, 250), y=-2218, z=565), *CHROME)
    g_void = s3d.material(s3d.at(s3d.box("grille_backing", 800, 24, 205), y=-2230, z=588), *WELL_DARK)
    g_cross = s3d.material(s3d.at(s3d.box("grille_crossbar", 796, 22, 34), y=-2236, z=672), *CHROME)
    fascia.extend([g_frame, g_void, g_cross])

    for k, sx in enumerate((1, -1)):
        hl = s3d.material(s3d.at(s3d.box(f"headlamp_{k}", 235, 36, 138), x=sx * 595, y=-2210, z=665), *HEADLAMP)
        amb = s3d.material(s3d.at(s3d.box(f"turn_amber_{k}", 235, 34, 62), x=sx * 595, y=-2214, z=588), *AMBER)
        tl = s3d.material(s3d.at(s3d.box(f"taillamp_{k}", 118, 52, 275), x=sx * 775, y=2208, z=585), *TAILLAMP)
        fascia.extend([hl, amb, tl])
    parts.append(s3d.group("lighting_and_grille", *fascia))

    # 5. Four truck steelie wheels
    for tag, sx, wy in (("wheel_fl", 1, AXLE_Y_FRONT), ("wheel_fr", -1, AXLE_Y_FRONT), ("wheel_rl", 1, AXLE_Y_REAR), ("wheel_rr", -1, AXLE_Y_REAR)):
        parts.append(_make_wheel(tag, sx, wy))

    return s3d.assembly("garage_pickup", *parts)


if __name__ == "__main__":
    s3d.export(build(), "garage_pickup.glb")
