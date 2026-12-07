"""Kolmogorov 1.5-box family minivan: 1940 x 4980 x 1860 mm.

Authored in sand3d mm Z-up with nose at -Y (-2490) and tail at +Y (+2490),
seated on tire contact at Z = 0. Matches minivan.ts proportions with short sloped
hood, long tall 8-window cabin, sliding-door tracks, roof rails, and upright hatch.
"""
import math
import sand3d as s3d

BODY_PAINT = ("painted_metal", "#B8B4AC")
TRIM_DARK = ("plastic", "#23272D")
WELL_DARK = ("plastic", "#0E1013")
ALLOY = ("aluminium", "#C8CFD8")
CHROME = ("chrome", "#D6DCE4")
GLASS = ("glass", "#243749")
HEADLAMP = ("light", "#EEF4FA")
AMBER = ("light", "#E88B1C")
TAILLAMP = ("light", "#C42222")
TIRE = ("rubber", "#1C1F24")

WHEEL_D = 680
WHEEL_R = WHEEL_D // 2
WHEEL_W = 230
AXLE_Y_FRONT = -1520
AXLE_Y_REAR = 1560
TRACK_X = 835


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
    sh_in = s3d.at(s3d.material(s3d.cylinder(f"{tag}_shin", WHEEL_D - 44, 12), *TIRE), x=x_in, y=wy, z=WHEEL_R, ry=ry)
    sh_out = s3d.at(s3d.material(s3d.cylinder(f"{tag}_shout", WHEEL_D - 44, 12), *TIRE), x=x_in + side * (WHEEL_W - 12), y=wy, z=WHEEL_R, ry=ry)
    rim_in = s3d.at(s3d.material(s3d.cylinder(f"{tag}_rim", 435, 16), *WELL_DARK), x=x_in + side * (WHEEL_W - 15), y=wy, z=WHEEL_R, ry=ry)
    rim_lip = s3d.at(s3d.material(s3d.cylinder(f"{tag}_lip", 452, 10), *ALLOY), x=x_in + side * (WHEEL_W - 7), y=wy, z=WHEEL_R, ry=ry)
    hub = s3d.at(s3d.material(s3d.cylinder(f"{tag}_hub", 126, 14), *ALLOY), x=x_in + side * (WHEEL_W - 2), y=wy, z=WHEEL_R, ry=ry)

    spokes = []
    for i in range(7):
        ang = math.radians(i * (360.0 / 7.0))
        sy = wy + math.cos(ang) * 112
        sz = WHEEL_R + math.sin(ang) * 112
        sp = s3d.at(s3d.material(s3d.box(f"{tag}_spoke_{i}", 16, 185, 24), *ALLOY),
                    x=x_in + side * (WHEEL_W - 1), y=sy, z=sz, rx=math.degrees(ang))
        spokes.append(sp)
    return s3d.group(tag, tire_main, sh_in, sh_out, rim_in, rim_lip, hub, *spokes)


def build():
    s3d.facets(16)
    parts = []

    # 1. Long 1.5-box minivan lower hull (y = -2425 .. +2425)
    stations = [
        (-2425, _hull_section(1620, 1770, 1660, 265, 560, 820)),
        (-2020, _hull_section(1790, 1910, 1820, 240, 620, 965)),
        (-1520, _hull_section(1840, 1940, 1880, 240, 645, 1035)),
        (-1250, _hull_section(1840, 1940, 1880, 240, 650, 1040)),
        (1560,  _hull_section(1840, 1940, 1880, 240, 650, 1040)),
        (2425,  _hull_section(1740, 1860, 1800, 275, 645, 1025)),
    ]
    hull = s3d.material(s3d.loft("minivan_hull", *[s3d.at(s, y=yv, z=0, rx=90) for yv, s in stations]), *BODY_PAINT)

    # Cut 4 wheel wells + dark liners
    arch_prof = s3d.poly([(-400, -240), (400, -240), (400, 62), (260, 372), (-260, 372), (-400, 62)])
    liner_prof = s3d.poly([(-386, -140), (386, -140), (386, 54), (248, 356), (-248, 356), (-386, 54)])
    cutters, liners = [], []
    for tag, sx, wy in (("fl", 1, AXLE_Y_FRONT), ("fr", -1, AXLE_Y_FRONT), ("rl", 1, AXLE_Y_REAR), ("rr", -1, AXLE_Y_REAR)):
        cutters.append(s3d.at(s3d.extrude(f"arch_cut_{tag}", arch_prof, 360), x=sx * 665, y=wy, z=WHEEL_R, rx=90, rz=90 if sx > 0 else -90))
        ln = s3d.material(s3d.extrude(f"well_liner_{tag}", liner_prof, 24), *WELL_DARK)
        liners.append(s3d.at(ln, x=sx * 665, y=wy, z=WHEEL_R, rx=90, rz=90 if sx > 0 else -90))
    hull = s3d.cut(hull, *cutters)
    parts.append(hull)
    parts.append(s3d.group("wheel_wells", *liners))

    # 2. Long tall 8-window minivan greenhouse (z = 1040 .. 1820)
    side_cab = s3d.at(
        s3d.extrude("cab_side", s3d.poly([(-1440, 0), (2380, 0), (2210, 780), (-720, 780)]), 1880, both=True),
        z=1040, rx=90, rz=90,
    )
    front_cab = s3d.at(
        s3d.extrude("cab_front", s3d.poly([(-920, 0), (920, 0), (820, 780), (-820, 780)]), 4000, both=True),
        y=470, z=1040, rx=90,
    )
    cab_shell = s3d.material(s3d.intersect(side_cab, front_cab), *BODY_PAINT)

    w1_cut = s3d.at(s3d.extrude("wcut_1", s3d.poly([(-1285, 44), (-145, 44), (-145, 705), (-665, 705)]), 2020, both=True), z=1040, rx=90, rz=90)
    w2_cut = s3d.at(s3d.extrude("wcut_2", s3d.poly([(-65, 44), (1055, 44), (1055, 705), (-65, 705)]), 2020, both=True), z=1040, rx=90, rz=90)
    w3_cut = s3d.at(s3d.extrude("wcut_3", s3d.poly([(1140, 44), (2245, 44), (2120, 705), (1140, 705)]), 2020, both=True), z=1040, rx=90, rz=90)
    ws_cut = s3d.at(s3d.extrude("wcut_ws", s3d.poly([(-800, 44), (800, 44), (720, 705), (-720, 705)]), 4000, both=True), y=470, z=1040, rx=90)
    cab_frame = s3d.cut(cab_shell, w1_cut, w2_cut, w3_cut, ws_cut)

    g_side = s3d.at(s3d.extrude("glass_side", s3d.poly([(-1410, 22), (2350, 22), (2185, 745), (-698, 745)]), 1840, both=True), z=1040, rx=90, rz=90)
    g_front = s3d.at(s3d.extrude("glass_front", s3d.poly([(-894, 22), (894, 22), (796, 745), (-796, 745)]), 3940, both=True), y=470, z=1040, rx=90)
    glass_core = s3d.material(s3d.intersect(g_side, g_front), *GLASS)
    parts.extend([cab_frame, glass_core])

    # 3. Roof rails (z = 1860 mm), sliding door tracks, bumpers (Y = -2490 .. +2490), mirrors
    trim = []
    f_bmp = s3d.material(s3d.at(s3d.box("front_bumper", 1840, 145, 195), y=-2418, z=255), *TRIM_DARK)
    r_bmp = s3d.material(s3d.at(s3d.box("rear_bumper", 1860, 145, 195), y=2418, z=265), *TRIM_DARK)
    trim.extend([f_bmp, r_bmp])

    for k, sx in enumerate((1, -1)):
        rail = s3d.material(s3d.at(s3d.box(f"roof_rail_{k}", 38, 2560, 40), x=sx * 685, y=720, z=1820), *TRIM_DARK)
        track = s3d.material(s3d.at(s3d.box(f"sliding_track_{k}", 16, 1180, 24), x=sx * 955, y=1560, z=985), *WELL_DARK)
        rub = s3d.material(s3d.at(s3d.box(f"side_molding_{k}", 20, 2220, 46), x=sx * 965, y=10, z=480), *TRIM_DARK)
        stalk = s3d.material(s3d.at(s3d.box(f"mirror_stalk_{k}", 52, 42, 34), x=sx * 905, y=-1090, z=1075), *TRIM_DARK)
        head = s3d.material(s3d.at(s3d.box(f"mirror_head_{k}", 95, 88, 125), x=sx * 960, y=-1080, z=1045), *BODY_PAINT)
        dh_f = s3d.material(s3d.at(s3d.box(f"handle_f_{k}", 18, 125, 30), x=sx * 935, y=-220, z=920), *TRIM_DARK)
        dh_s = s3d.material(s3d.at(s3d.box(f"handle_slide_{k}", 18, 125, 30), x=sx * 935, y=20, z=920), *TRIM_DARK)
        trim.extend([rail, track, rub, stalk, head, dh_f, dh_s])

    exh = s3d.material(s3d.at(s3d.cylinder("exhaust_pipe", 68, 150), x=-540, y=2360, z=250, rx=90), *CHROME)
    trim.append(exh)
    parts.append(s3d.group("bumpers_and_trim", *trim))

    # 4. Wide chrome-slatted grille, big wraparound headlamps, tall rear minivan taillights
    fascia = []
    g_back = s3d.material(s3d.at(s3d.box("grille_void", 840, 26, 180), y=-2434, z=565), *WELL_DARK)
    fascia.append(g_back)
    for i, sz in enumerate((595, 645, 695)):
        slat = s3d.material(s3d.at(s3d.box(f"grille_slat_{i}", 820, 18, 16), y=-2442, z=sz), *CHROME)
        fascia.append(slat)

    for k, sx in enumerate((1, -1)):
        hl = s3d.material(s3d.at(s3d.box(f"headlamp_{k}", 270, 42, 165), x=sx * 590, y=-2418, z=580), *HEADLAMP)
        amb = s3d.material(s3d.at(s3d.box(f"corner_amber_{k}", 95, 78, 165), x=sx * 770, y=-2388, z=580), *AMBER)
        tl = s3d.material(s3d.at(s3d.box(f"taillamp_{k}", 155, 56, 360), x=sx * 820, y=2422, z=700), *TAILLAMP)
        fascia.extend([hl, amb, tl])
    parts.append(s3d.group("lighting_and_grille", *fascia))

    # 5. Four 7-spoke minivan alloy wheels
    for tag, sx, wy in (("wheel_fl", 1, AXLE_Y_FRONT), ("wheel_fr", -1, AXLE_Y_FRONT), ("wheel_rl", 1, AXLE_Y_REAR), ("wheel_rr", -1, AXLE_Y_REAR)):
        parts.append(_make_wheel(tag, sx, wy))

    return s3d.assembly("garage_minivan", *parts)


if __name__ == "__main__":
    s3d.export(build(), "garage_minivan.glb")
