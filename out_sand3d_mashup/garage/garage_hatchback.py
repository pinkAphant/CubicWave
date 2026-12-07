"""Kolmogorov compact hot hatchback: 1720 x 4120 x 1410 mm.

Authored in sand3d mm Z-up with nose at -Y (-2060) and tail at +Y (+2060),
seated on tire contact at Z = 0. Short-overhang 2-box hatchback with steeply
raked rear tailgate glass, roof spoiler, black fender arches, fog lamps, and alloys.
"""
import math
import sand3d as s3d

BODY_PAINT = ("painted_metal", "#C63A2B")
TRIM_DARK = ("plastic", "#1E2228")
WELL_DARK = ("plastic", "#0E1013")
ALLOY = ("aluminium", "#C5CCD6")
CHROME = ("chrome", "#D2D8E0")
GLASS = ("glass", "#243647")
HEADLAMP = ("light", "#EEF4FA")
AMBER = ("light", "#E88B1C")
FOG = ("light", "#F5D24C")
TAILLAMP = ("light", "#C82020")
TIRE = ("rubber", "#1B1E22")

WHEEL_D = 620
WHEEL_R = WHEEL_D // 2
WHEEL_W = 215
AXLE_Y_FRONT = -1240
AXLE_Y_REAR = 1260
TRACK_X = 735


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

    tire_main = s3d.at(s3d.material(s3d.cylinder(f"{tag}_tire", WHEEL_D, WHEEL_W - 22), *TIRE), x=x_in + side * 11, y=wy, z=WHEEL_R, ry=ry)
    sh_in = s3d.at(s3d.material(s3d.cylinder(f"{tag}_shin", WHEEL_D - 38, 11), *TIRE), x=x_in, y=wy, z=WHEEL_R, ry=ry)
    sh_out = s3d.at(s3d.material(s3d.cylinder(f"{tag}_shout", WHEEL_D - 38, 11), *TIRE), x=x_in + side * (WHEEL_W - 11), y=wy, z=WHEEL_R, ry=ry)
    rim_in = s3d.at(s3d.material(s3d.cylinder(f"{tag}_rim", 400, 16), *WELL_DARK), x=x_in + side * (WHEEL_W - 15), y=wy, z=WHEEL_R, ry=ry)
    rim_lip = s3d.at(s3d.material(s3d.cylinder(f"{tag}_lip", 418, 10), *ALLOY), x=x_in + side * (WHEEL_W - 8), y=wy, z=WHEEL_R, ry=ry)
    hub = s3d.at(s3d.material(s3d.cylinder(f"{tag}_hub", 110, 14), *ALLOY), x=x_in + side * (WHEEL_W - 3), y=wy, z=WHEEL_R, ry=ry)

    spokes = []
    for i in range(6):
        ang = math.radians(i * 60)
        sy = wy + math.cos(ang) * 102
        sz = WHEEL_R + math.sin(ang) * 102
        sp = s3d.at(s3d.material(s3d.box(f"{tag}_spoke_{i}", 16, 170, 28), *ALLOY),
                    x=x_in + side * (WHEEL_W - 2), y=sy, z=sz, rx=math.degrees(ang))
        spokes.append(sp)
    return s3d.group(tag, tire_main, sh_in, sh_out, rim_in, rim_lip, hub, *spokes)


def build():
    s3d.facets(16)
    parts = []

    # 1. Compact 2-box lower hull (y = -2000 .. +2000)
    stations = [
        (-2000, _hull_section(1440, 1560, 1460, 240, 480, 695)),
        (-1680, _hull_section(1580, 1690, 1600, 220, 520, 775)),
        (-1240, _hull_section(1620, 1720, 1640, 220, 540, 825)),
        (-920,  _hull_section(1620, 1720, 1650, 220, 550, 845)),
        (1320,  _hull_section(1620, 1720, 1650, 220, 550, 855)),
        (2000,  _hull_section(1520, 1640, 1560, 260, 545, 840)),
    ]
    hull = s3d.material(s3d.loft("hatch_hull", *[s3d.at(s, y=yv, z=0, rx=90) for yv, s in stations]), *BODY_PAINT)

    # Wheel well cuts & dark liners
    arch_prof = s3d.poly([(-360, -230), (360, -230), (360, 55), (235, 345), (-235, 345), (-360, 55)])
    liner_prof = s3d.poly([(-348, -135), (348, -135), (348, 48), (224, 332), (-224, 332), (-348, 48)])
    cutters, liners = [], []
    for tag, sx, wy in (("fl", 1, AXLE_Y_FRONT), ("fr", -1, AXLE_Y_FRONT), ("rl", 1, AXLE_Y_REAR), ("rr", -1, AXLE_Y_REAR)):
        cutters.append(s3d.at(s3d.extrude(f"arch_cut_{tag}", arch_prof, 330), x=sx * 575, y=wy, z=WHEEL_R, rx=90, rz=90 if sx > 0 else -90))
        ln = s3d.material(s3d.extrude(f"well_liner_{tag}", liner_prof, 22), *WELL_DARK)
        liners.append(s3d.at(ln, x=sx * 575, y=wy, z=WHEEL_R, rx=90, rz=90 if sx > 0 else -90))

    hull = s3d.cut(hull, *cutters)
    parts.append(hull)
    parts.append(s3d.group("wheel_wells", *liners))

    # 2. Steep-tail hatchback greenhouse (z = 845 .. 1410)
    side_cab = s3d.at(
        s3d.extrude("cab_side", s3d.poly([(-920, 0), (1950, 0), (1560, 565), (-340, 565)]), 1660, both=True),
        z=845, rx=90, rz=90,
    )
    front_cab = s3d.at(
        s3d.extrude("cab_front", s3d.poly([(-810, 0), (810, 0), (665, 565), (-665, 565)]), 3000, both=True),
        y=500, z=845, rx=90,
    )
    cab_shell = s3d.material(s3d.intersect(side_cab, front_cab), *BODY_PAINT)

    wf_cut = s3d.at(s3d.extrude("wcut_f", s3d.poly([(-815, 42), (320, 42), (320, 505), (-295, 505)]), 1800, both=True), z=845, rx=90, rz=90)
    wr_cut = s3d.at(s3d.extrude("wcut_r", s3d.poly([(390, 42), (1735, 42), (1440, 505), (390, 505)]), 1800, both=True), z=845, rx=90, rz=90)
    ws_cut = s3d.at(s3d.extrude("wcut_ws", s3d.poly([(-690, 42), (690, 42), (575, 505), (-575, 505)]), 3000, both=True), y=500, z=845, rx=90)
    cab_frame = s3d.cut(cab_shell, wf_cut, wr_cut, ws_cut)

    g_side = s3d.at(s3d.extrude("glass_side", s3d.poly([(-892, 20), (1920, 20), (1538, 535), (-320, 535)]), 1620, both=True), z=845, rx=90, rz=90)
    g_front = s3d.at(s3d.extrude("glass_front", s3d.poly([(-786, 20), (786, 20), (642, 535), (-642, 535)]), 2940, both=True), y=500, z=845, rx=90)
    glass_core = s3d.material(s3d.intersect(g_side, g_front), *GLASS)
    parts.extend([cab_frame, glass_core])

    # 3. Roof spoiler, chunky bumpers (Y = -2060 .. +2060), side cladding, mirrors, exhaust
    trim = []
    spoiler = s3d.material(s3d.at(s3d.box("roof_spoiler", 1320, 180, 42), y=1620, z=1382, rx=-10), *TRIM_DARK)
    f_bmp = s3d.material(s3d.at(s3d.box("front_bumper", 1620, 145, 180), y=-1988, z=225), *TRIM_DARK)
    r_bmp = s3d.material(s3d.at(s3d.box("rear_bumper", 1640, 145, 185), y=1988, z=240), *TRIM_DARK)
    f_red_stripe = s3d.material(s3d.at(s3d.box("front_red_trim", 1560, 20, 18), y=-2058, z=325), *BODY_PAINT)
    trim.extend([spoiler, f_bmp, r_bmp, f_red_stripe])

    for k, sx in enumerate((1, -1)):
        stalk = s3d.material(s3d.at(s3d.box(f"mirror_stalk_{k}", 48, 38, 30), x=sx * 795, y=-690, z=885), *TRIM_DARK)
        head = s3d.material(s3d.at(s3d.box(f"mirror_head_{k}", 88, 78, 86), x=sx * 848, y=-680, z=870), *TRIM_DARK)
        skirt = s3d.material(s3d.at(s3d.box(f"side_skirt_{k}", 28, 1740, 62), x=sx * 848, y=10, z=235), *TRIM_DARK)
        rub = s3d.material(s3d.at(s3d.box(f"door_rub_{k}", 20, 1680, 48), x=sx * 860, y=20, z=470), *TRIM_DARK)
        dh = s3d.material(s3d.at(s3d.box(f"handle_{k}", 18, 118, 28), x=sx * 826, y=120, z=755), *TRIM_DARK)
        trim.extend([stalk, head, skirt, rub, dh])

    exh = s3d.material(s3d.at(s3d.cylinder("sport_exhaust", 76, 150), x=-460, y=1930, z=235, rx=90), *CHROME)
    wiper = s3d.material(s3d.at(s3d.box("rear_wiper", 320, 16, 18), x=-60, y=1945, z=910, ry=12), *TRIM_DARK)
    trim.extend([exh, wiper])
    parts.append(s3d.group("bumpers_and_trim", *trim))

    # 4. Grille, headlamps, yellow fog lamps, stacked hatchback taillights
    fascia = []
    grille = s3d.material(s3d.at(s3d.box("grille_bar", 760, 32, 145), y=-2008, z=485), *WELL_DARK)
    g_ring = s3d.material(s3d.at(s3d.box("grille_red_trim", 780, 18, 18), y=-2018, z=485), *BODY_PAINT)
    fascia.extend([grille, g_ring])

    for k, sx in enumerate((1, -1)):
        hl = s3d.material(s3d.at(s3d.box(f"headlamp_{k}", 230, 34, 130), x=sx * 525, y=-2002, z=490), *HEADLAMP)
        amb = s3d.material(s3d.at(s3d.box(f"corner_amber_{k}", 85, 65, 130), x=sx * 682, y=-1980, z=490), *AMBER)
        fog = s3d.material(s3d.at(s3d.box(f"foglamp_{k}", 145, 28, 72), x=sx * 465, y=-2056, z=280), *FOG)
        tl = s3d.material(s3d.at(s3d.box(f"taillamp_{k}", 260, 48, 155), x=sx * 565, y=1998, z=615), *TAILLAMP)
        t_amb = s3d.material(s3d.at(s3d.box(f"tail_amber_{k}", 260, 44, 48), x=sx * 565, y=2002, z=562), *AMBER)
        fascia.extend([hl, amb, fog, tl, t_amb])
    parts.append(s3d.group("lighting_and_grille", *fascia))

    # 5. Four 6-spoke wheels
    for tag, sx, wy in (("wheel_fl", 1, AXLE_Y_FRONT), ("wheel_fr", -1, AXLE_Y_FRONT), ("wheel_rl", 1, AXLE_Y_REAR), ("wheel_rr", -1, AXLE_Y_REAR)):
        parts.append(_make_wheel(tag, sx, wy))

    return s3d.assembly("garage_hatchback", *parts)


if __name__ == "__main__":
    s3d.export(build(), "garage_hatchback.glb")
