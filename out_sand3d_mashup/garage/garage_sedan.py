"""Kolmogorov 4-door street sedan: 1780 x 4760 x 1460 mm.

Authored in sand3d mm Z-up with nose at -Y (-2380) and tail at +Y (+2380),
seated on tire contact at Z = 0. Station-lofted 3-box body with cut wheel wells,
tumblehome 6-window greenhouse, slatted grille, bumpers, lamps, and 5-spoke wheels.
"""
import math
import sand3d as s3d

BODY_PAINT = ("painted_metal", "#2563EB")
TRIM_DARK = ("plastic", "#22262C")
WELL_DARK = ("plastic", "#0E1013")
CHROME = ("chrome", "#CFD6DF")
ALLOY = ("aluminium", "#BCC4CE")
GLASS = ("glass", "#273B4E")
HEADLAMP = ("light", "#EEF4FA")
AMBER = ("light", "#E88B1C")
TAILLAMP = ("light", "#C42222")
TIRE = ("rubber", "#1C1F24")

WHEEL_D = 660
WHEEL_R = WHEEL_D // 2
WHEEL_W = 230
AXLE_Y_FRONT = -1360
AXLE_Y_REAR = 1340
TRACK_X = 765


def _hull_section(w_bot: int, w_waist: int, w_top: int, z_bot: int, z_waist: int, z_top: int):
    hb, hw, ht = w_bot // 2, w_waist // 2, w_top // 2
    return s3d.poly([
        (-hb, z_bot),
        (hb, z_bot),
        (hw, z_waist),
        (ht, z_top),
        (-ht, z_top),
        (-hw, z_waist),
    ])


def _make_wheel(tag: str, side: int, wy: int):
    cx = side * TRACK_X
    ry = 90 if side > 0 else -90
    x_in = cx - side * (WHEEL_W // 2)

    tire_main = s3d.material(s3d.cylinder(f"{tag}_tire", WHEEL_D, WHEEL_W - 24), *TIRE)
    tire_main = s3d.at(tire_main, x=x_in + side * 12, y=wy, z=WHEEL_R, ry=ry)

    sh_in = s3d.material(s3d.cylinder(f"{tag}_shin", WHEEL_D - 42, 12), *TIRE)
    sh_in = s3d.at(sh_in, x=x_in, y=wy, z=WHEEL_R, ry=ry)

    sh_out = s3d.material(s3d.cylinder(f"{tag}_shout", WHEEL_D - 42, 12), *TIRE)
    sh_out = s3d.at(sh_out, x=x_in + side * (WHEEL_W - 12), y=wy, z=WHEEL_R, ry=ry)

    rim_barrel = s3d.material(s3d.cylinder(f"{tag}_rim", 430, 18), *WELL_DARK)
    rim_barrel = s3d.at(rim_barrel, x=x_in + side * (WHEEL_W - 16), y=wy, z=WHEEL_R, ry=ry)

    rim_lip = s3d.material(s3d.cylinder(f"{tag}_lip", 448, 10), *ALLOY)
    rim_lip = s3d.at(rim_lip, x=x_in + side * (WHEEL_W - 8), y=wy, z=WHEEL_R, ry=ry)

    hub = s3d.material(s3d.cylinder(f"{tag}_hub", 118, 16), *ALLOY)
    hub = s3d.at(hub, x=x_in + side * (WHEEL_W - 4), y=wy, z=WHEEL_R, ry=ry)

    spokes = []
    for i in range(5):
        ang = math.radians(i * 72)
        sy = wy + math.cos(ang) * 110
        sz = WHEEL_R + math.sin(ang) * 110
        sp = s3d.material(s3d.box(f"{tag}_spoke_{i}", 18, 185, 36), *ALLOY)
        sp = s3d.at(sp, x=x_in + side * (WHEEL_W - 2), y=sy, z=sz, rx=math.degrees(ang))
        spokes.append(sp)

    return s3d.group(tag, tire_main, sh_in, sh_out, rim_barrel, rim_lip, hub, *spokes)


def build():
    s3d.facets(16)
    parts = []

    # 1. Station-lofted 3-box lower hull (y = -2320 .. +2320)
    stations = [
        (-2320, _hull_section(1480, 1610, 1500, 265, 500, 710)),
        (-1960, _hull_section(1620, 1740, 1640, 240, 540, 795)),
        (-1360, _hull_section(1680, 1780, 1690, 240, 560, 845)),
        (-1020, _hull_section(1680, 1780, 1700, 240, 565, 860)),
        (1320,  _hull_section(1680, 1780, 1700, 240, 565, 860)),
        (1650,  _hull_section(1660, 1760, 1670, 250, 560, 850)),
        (2320,  _hull_section(1520, 1650, 1540, 285, 550, 815)),
    ]
    placed = [s3d.at(sec, y=yv, z=0, rx=90) for yv, sec in stations]
    hull = s3d.material(s3d.loft("sedan_hull", *placed), *BODY_PAINT)

    # Cut wheel wells and add inner wheelhouse liners
    arch_prof = s3d.poly([
        (-385, -240), (385, -240), (385, 60),
        (250, 365), (-250, 365), (-385, 60),
    ])
    liner_prof = s3d.poly([
        (-372, -140), (372, -140), (372, 52),
        (238, 350), (-238, 350), (-372, 52),
    ])
    cutters = []
    liners = []
    for tag, sx, wy in (
        ("fl", 1, AXLE_Y_FRONT),
        ("fr", -1, AXLE_Y_FRONT),
        ("rl", 1, AXLE_Y_REAR),
        ("rr", -1, AXLE_Y_REAR),
    ):
        c = s3d.at(s3d.extrude(f"arch_cut_{tag}", arch_prof, 350),
                   x=sx * 595, y=wy, z=WHEEL_R, rx=90, rz=90 if sx > 0 else -90)
        cutters.append(c)
        ln = s3d.material(s3d.extrude(f"well_liner_{tag}", liner_prof, 24), *WELL_DARK)
        ln = s3d.at(ln, x=sx * 595, y=wy, z=WHEEL_R, rx=90, rz=90 if sx > 0 else -90)
        liners.append(ln)

    hull = s3d.cut(hull, *cutters)
    parts.append(hull)
    parts.append(s3d.group("wheel_wells", *liners))

    # 2. Tumblehome 6-window sedan greenhouse (z = 860 .. 1460)
    side_cab = s3d.at(
        s3d.extrude("cab_side", s3d.poly([(-1020, 0), (1380, 0), (880, 600), (-420, 600)]), 1720, both=True),
        z=860, rx=90, rz=90,
    )
    front_cab = s3d.at(
        s3d.extrude("cab_front", s3d.poly([(-840, 0), (840, 0), (680, 600), (-680, 600)]), 2600, both=True),
        y=180, z=860, rx=90,
    )
    cab_shell = s3d.material(s3d.intersect(side_cab, front_cab), *BODY_PAINT)

    wf_cut = s3d.at(s3d.extrude("wcut_f", s3d.poly([(-910, 42), (90, 42), (90, 535), (-370, 535)]), 1860, both=True), z=860, rx=90, rz=90)
    wr_cut = s3d.at(s3d.extrude("wcut_r", s3d.poly([(155, 42), (820, 42), (735, 535), (155, 535)]), 1860, both=True), z=860, rx=90, rz=90)
    wo_cut = s3d.at(s3d.extrude("wcut_o", s3d.poly([(880, 42), (1245, 42), (835, 520), (800, 535)]), 1860, both=True), z=860, rx=90, rz=90)
    ws_cut = s3d.at(s3d.extrude("wcut_ws", s3d.poly([(-720, 42), (720, 42), (590, 535), (-590, 535)]), 2600, both=True), y=180, z=860, rx=90)

    cab_frame = s3d.cut(cab_shell, wf_cut, wr_cut, wo_cut, ws_cut)

    g_side = s3d.at(s3d.extrude("glass_side", s3d.poly([(-990, 20), (1350, 20), (860, 565), (-400, 565)]), 1680, both=True), z=860, rx=90, rz=90)
    g_front = s3d.at(s3d.extrude("glass_front", s3d.poly([(-815, 20), (815, 20), (656, 565), (-656, 565)]), 2540, both=True), y=180, z=860, rx=90)
    glass_core = s3d.material(s3d.intersect(g_side, g_front), *GLASS)

    parts.extend([cab_frame, glass_core])

    # 3. Front & rear bumpers (span Y = -2380 .. +2380 = 4760 mm)
    trim = []
    f_bmp = s3d.material(s3d.at(s3d.box("front_bumper", 1680, 140, 170), y=-2310, z=250), *TRIM_DARK)
    r_bmp = s3d.material(s3d.at(s3d.box("rear_bumper", 1680, 140, 175), y=2310, z=265), *TRIM_DARK)
    f_lip = s3d.material(s3d.at(s3d.box("front_chin_lip", 1580, 80, 42), y=-2325, z=225), *TRIM_DARK)
    trim.extend([f_bmp, r_bmp, f_lip])

    # Side mirrors, rub strips, door handles, dual exhaust
    for k, sx in enumerate((1, -1)):
        stalk = s3d.material(s3d.at(s3d.box(f"mirror_stalk_{k}", 55, 42, 32), x=sx * 825, y=-760, z=905), *TRIM_DARK)
        head = s3d.material(s3d.at(s3d.box(f"mirror_head_{k}", 95, 85, 95), x=sx * 885, y=-750, z=885), *BODY_PAINT)
        rub = s3d.material(s3d.at(s3d.box(f"door_rub_{k}", 20, 1760, 36), x=sx * 890, y=60, z=470), *TRIM_DARK)
        dh_f = s3d.material(s3d.at(s3d.box(f"handle_f_{k}", 18, 120, 28), x=sx * 855, y=-40, z=765), *TRIM_DARK)
        dh_r = s3d.material(s3d.at(s3d.box(f"handle_r_{k}", 18, 120, 28), x=sx * 855, y=720, z=765), *TRIM_DARK)
        exh = s3d.material(s3d.at(s3d.cylinder(f"exhaust_{k}", 72, 160), x=sx * 540, y=2240, z=255, rx=90), *CHROME)
        trim.extend([stalk, head, rub, dh_f, dh_r, exh])
    parts.append(s3d.group("bumpers_and_trim", *trim))

    # 4. Grille, headlamps, amber turn signals, taillights
    fascia = []
    g_frame = s3d.material(s3d.at(s3d.box("grille_frame", 720, 34, 175), y=-2326, z=485), *CHROME)
    g_back = s3d.material(s3d.at(s3d.box("grille_void", 670, 22, 140), y=-2338, z=502), *WELL_DARK)
    fascia.extend([g_frame, g_back])
    for i, sz in enumerate((522, 558, 594)):
        slat = s3d.material(s3d.at(s3d.box(f"grille_slat_{i}", 660, 16, 12), y=-2346, z=sz), *CHROME)
        fascia.append(slat)

    for k, sx in enumerate((1, -1)):
        hl = s3d.material(s3d.at(s3d.box(f"headlamp_{k}", 240, 34, 125), x=sx * 525, y=-2318, z=505), *HEADLAMP)
        amb = s3d.material(s3d.at(s3d.box(f"corner_amber_{k}", 95, 70, 125), x=sx * 695, y=-2292, z=505), *AMBER)
        tl = s3d.material(s3d.at(s3d.box(f"taillamp_{k}", 280, 48, 145), x=sx * 575, y=2316, z=565), *TAILLAMP)
        rev = s3d.material(s3d.at(s3d.box(f"reverselamp_{k}", 110, 44, 52), x=sx * 425, y=2320, z=565), *HEADLAMP)
        fascia.extend([hl, amb, tl, rev])

    plate = s3d.material(s3d.at(s3d.box("rear_plate", 310, 14, 155), y=2332, z=540), *CHROME)
    fascia.append(plate)
    parts.append(s3d.group("lighting_and_grille", *fascia))

    # 5. Four 5-spoke wheels
    for tag, sx, wy in (
        ("wheel_fl", 1, AXLE_Y_FRONT),
        ("wheel_fr", -1, AXLE_Y_FRONT),
        ("wheel_rl", 1, AXLE_Y_REAR),
        ("wheel_rr", -1, AXLE_Y_REAR),
    ):
        parts.append(_make_wheel(tag, sx, wy))

    return s3d.assembly("garage_sedan", *parts)


if __name__ == "__main__":
    s3d.export(build(), "garage_sedan.glb")
