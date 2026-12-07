"""Kolmogorov 2-door fastback sport coupe: 1780 x 4450 x 1380 mm.

Authored in sand3d mm Z-up with nose at -Y (-2225) and tail at +Y (+2225),
seated on tire contact at Z = 0. Low-slung 2-door fastback with long hood,
sweeping raked backlight, ducktail lip spoiler, aero mirrors, and 5-spoke wheels.
"""
import math
import sand3d as s3d

BODY_PAINT = ("painted_metal", "#E59A18")
TRIM_DARK = ("plastic", "#1C2026")
WELL_DARK = ("plastic", "#0E1013")
ALLOY = ("aluminium", "#C6CDD6")
CHROME = ("chrome", "#D4DAE2")
GLASS = ("glass", "#233445")
HEADLAMP = ("light", "#EEF4FA")
AMBER = ("light", "#E88B1C")
TAILLAMP = ("light", "#C82020")
TIRE = ("rubber", "#1B1E22")

WHEEL_D = 650
WHEEL_R = WHEEL_D // 2
WHEEL_W = 240
AXLE_Y_FRONT = -1360
AXLE_Y_REAR = 1340
TRACK_X = 770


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

    tire_main = s3d.at(s3d.material(s3d.cylinder(f"{tag}_tire", WHEEL_D, WHEEL_W - 24), *TIRE), x=x_in + side * 12, y=wy, z=WHEEL_R, ry=ry)
    sh_in = s3d.at(s3d.material(s3d.cylinder(f"{tag}_shin", WHEEL_D - 42, 12), *TIRE), x=x_in, y=wy, z=WHEEL_R, ry=ry)
    sh_out = s3d.at(s3d.material(s3d.cylinder(f"{tag}_shout", WHEEL_D - 42, 12), *TIRE), x=x_in + side * (WHEEL_W - 12), y=wy, z=WHEEL_R, ry=ry)
    rim_in = s3d.at(s3d.material(s3d.cylinder(f"{tag}_rim", 440, 18), *WELL_DARK), x=x_in + side * (WHEEL_W - 17), y=wy, z=WHEEL_R, ry=ry)
    rim_lip = s3d.at(s3d.material(s3d.cylinder(f"{tag}_lip", 458, 12), *ALLOY), x=x_in + side * (WHEEL_W - 9), y=wy, z=WHEEL_R, ry=ry)
    hub = s3d.at(s3d.material(s3d.cylinder(f"{tag}_hub", 115, 16), *ALLOY), x=x_in + side * (WHEEL_W - 3), y=wy, z=WHEEL_R, ry=ry)

    spokes = []
    for i in range(5):
        ang = math.radians(i * 72 + 18)
        sy = wy + math.cos(ang) * 112
        sz = WHEEL_R + math.sin(ang) * 112
        sp = s3d.at(s3d.material(s3d.box(f"{tag}_spoke_{i}", 18, 195, 34), *ALLOY),
                    x=x_in + side * (WHEEL_W - 2), y=sy, z=sz, rx=math.degrees(ang))
        spokes.append(sp)
    return s3d.group(tag, tire_main, sh_in, sh_out, rim_in, rim_lip, hub, *spokes)


def build():
    s3d.facets(16)
    parts = []

    # 1. Sleek low coupe lower hull (y = -2165 .. +2165)
    stations = [
        (-2165, _hull_section(1480, 1610, 1490, 225, 470, 680)),
        (-1820, _hull_section(1620, 1745, 1640, 210, 520, 770)),
        (-1360, _hull_section(1670, 1780, 1690, 210, 545, 835)),
        (-860,  _hull_section(1670, 1780, 1700, 210, 555, 860)),
        (1180,  _hull_section(1680, 1780, 1700, 215, 560, 865)),
        (1520,  _hull_section(1660, 1765, 1675, 225, 555, 855)),
        (2165,  _hull_section(1520, 1645, 1545, 265, 545, 815)),
    ]
    hull = s3d.material(s3d.loft("coupe_hull", *[s3d.at(s, y=yv, z=0, rx=90) for yv, s in stations]), *BODY_PAINT)

    # Wheel well cutouts + liners
    arch_prof = s3d.poly([(-380, -235), (380, -235), (380, 58), (245, 360), (-245, 360), (-380, 58)])
    liner_prof = s3d.poly([(-368, -135), (368, -135), (368, 50), (234, 345), (-234, 345), (-368, 50)])
    cutters, liners = [], []
    for tag, sx, wy in (("fl", 1, AXLE_Y_FRONT), ("fr", -1, AXLE_Y_FRONT), ("rl", 1, AXLE_Y_REAR), ("rr", -1, AXLE_Y_REAR)):
        cutters.append(s3d.at(s3d.extrude(f"arch_cut_{tag}", arch_prof, 350), x=sx * 595, y=wy, z=WHEEL_R, rx=90, rz=90 if sx > 0 else -90))
        ln = s3d.material(s3d.extrude(f"well_liner_{tag}", liner_prof, 24), *WELL_DARK)
        liners.append(s3d.at(ln, x=sx * 595, y=wy, z=WHEEL_R, rx=90, rz=90 if sx > 0 else -90))
    hull = s3d.cut(hull, *cutters)
    parts.append(hull)
    parts.append(s3d.group("wheel_wells", *liners))

    # Hood vent power dome
    h1 = s3d.at(s3d.poly([(-360, 0), (360, 0), (320, 26), (-320, 26)]), y=-2020, z=688, rx=90)
    h2 = s3d.at(s3d.poly([(-460, 0), (460, 0), (410, 32), (-410, 32)]), y=-900, z=848, rx=90)
    parts.append(s3d.material(s3d.loft("hood_bulge", h1, h2), *BODY_PAINT))

    # 2. Fastback 2-door greenhouse (z = 860 .. 1380)
    side_cab = s3d.at(
        s3d.extrude("cab_side", s3d.poly([(-860, 0), (1440, 0), (620, 520), (-220, 520)]), 1720, both=True),
        z=860, rx=90, rz=90,
    )
    front_cab = s3d.at(
        s3d.extrude("cab_front", s3d.poly([(-835, 0), (835, 0), (660, 520), (-660, 520)]), 2500, both=True),
        y=280, z=860, rx=90,
    )
    cab_shell = s3d.material(s3d.intersect(side_cab, front_cab), *BODY_PAINT)

    wf_cut = s3d.at(s3d.extrude("wcut_f", s3d.poly([(-735, 38), (385, 38), (385, 465), (-180, 465)]), 1860, both=True), z=860, rx=90, rz=90)
    wq_cut = s3d.at(s3d.extrude("wcut_q", s3d.poly([(455, 38), (1185, 38), (585, 450), (455, 465)]), 1860, both=True), z=860, rx=90, rz=90)
    ws_cut = s3d.at(s3d.extrude("wcut_ws", s3d.poly([(-710, 38), (710, 38), (568, 465), (-568, 465)]), 2500, both=True), y=280, z=860, rx=90)
    cab_frame = s3d.cut(cab_shell, wf_cut, wq_cut, ws_cut)

    g_side = s3d.at(s3d.extrude("glass_side", s3d.poly([(-832, 18), (1410, 18), (602, 492), (-202, 492)]), 1680, both=True), z=860, rx=90, rz=90)
    g_front = s3d.at(s3d.extrude("glass_front", s3d.poly([(-810, 18), (810, 18), (638, 492), (-638, 492)]), 2440, both=True), y=280, z=860, rx=90)
    glass_core = s3d.material(s3d.intersect(g_side, g_front), *GLASS)
    parts.extend([cab_frame, glass_core])

    # 3. Sport bumpers (Y = -2225 .. +2225), ducktail spoiler, aero mirrors, dual exhaust
    trim = []
    f_bmp = s3d.material(s3d.at(s3d.box("front_bumper", 1680, 130, 165), y=-2160, z=215), *TRIM_DARK)
    f_split = s3d.material(s3d.at(s3d.box("front_splitter", 1640, 110, 28), y=-2185, z=195), *TRIM_DARK)
    r_bmp = s3d.material(s3d.at(s3d.box("rear_bumper", 1660, 130, 175), y=2160, z=245), *TRIM_DARK)
    spoiler = s3d.material(s3d.at(s3d.box("ducktail_spoiler", 1500, 155, 58), y=2110, z=835, rx=18), *BODY_PAINT)
    trim.extend([f_bmp, f_split, r_bmp, spoiler])

    for k, sx in enumerate((1, -1)):
        stalk = s3d.material(s3d.at(s3d.box(f"mirror_stalk_{k}", 46, 36, 26), x=sx * 820, y=-590, z=885), *TRIM_DARK)
        head = s3d.material(s3d.at(s3d.box(f"mirror_head_{k}", 98, 92, 72), x=sx * 876, y=-575, z=875), *BODY_PAINT)
        skirt = s3d.material(s3d.at(s3d.box(f"side_skirt_{k}", 30, 1840, 56), x=sx * 876, y=-10, z=215), *TRIM_DARK)
        dh = s3d.material(s3d.at(s3d.box(f"handle_{k}", 16, 125, 26), x=sx * 852, y=240, z=755), *TRIM_DARK)
        exh = s3d.material(s3d.at(s3d.cylinder(f"exhaust_{k}", 82, 160), x=sx * 520, y=2100, z=230, rx=90), *CHROME)
        trim.extend([stalk, head, skirt, dh, exh])
    parts.append(s3d.group("bumpers_and_trim", *trim))

    # 4. Twin-bar sport grille, sleek headlamps, full-width rear taillight bar
    fascia = []
    g_void = s3d.material(s3d.at(s3d.box("grille_void", 740, 26, 130), y=-2172, z=455), *WELL_DARK)
    g_bar = s3d.material(s3d.at(s3d.box("grille_bar", 720, 18, 16), y=-2180, z=455), *CHROME)
    fascia.extend([g_void, g_bar])

    for k, sx in enumerate((1, -1)):
        hl = s3d.material(s3d.at(s3d.box(f"headlamp_{k}", 255, 36, 108), x=sx * 535, y=-2162, z=485), *HEADLAMP)
        amb = s3d.material(s3d.at(s3d.box(f"corner_amber_{k}", 85, 65, 108), x=sx * 705, y=-2136, z=485), *AMBER)
        tl = s3d.material(s3d.at(s3d.box(f"taillamp_{k}", 340, 44, 128), x=sx * 545, y=2164, z=585), *TAILLAMP)
        fascia.extend([hl, amb, tl])
    t_center = s3d.material(s3d.at(s3d.box("tail_center_bar", 750, 32, 92), y=2168, z=585), *TRIM_DARK)
    fascia.append(t_center)
    parts.append(s3d.group("lighting_and_grille", *fascia))

    # 5. Four 5-spoke wheels
    for tag, sx, wy in (("wheel_fl", 1, AXLE_Y_FRONT), ("wheel_fr", -1, AXLE_Y_FRONT), ("wheel_rl", 1, AXLE_Y_REAR), ("wheel_rr", -1, AXLE_Y_REAR)):
        parts.append(_make_wheel(tag, sx, wy))

    return s3d.assembly("garage_coupe", *parts)


if __name__ == "__main__":
    s3d.export(build(), "garage_coupe.glb")
