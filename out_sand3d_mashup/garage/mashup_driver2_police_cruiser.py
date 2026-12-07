"""Driver 2 1990s black-and-white police cruiser: 1980 x 5320 x 1590 mm.

Authored in sand3d mm Z-up with nose at -Y (-2660) and tail at +Y (+2660),
seated on tire contact at Z = 0. Full-size V8 interceptor sedan with panda
black-and-white livery, heavy front push-bar, red/blue rooftop strobe lightbar,
driver A-pillar spotlight, whip antenna, and black fleet steelies with chrome caps.
"""
import sand3d as s3d

BLACK_PAINT = ("painted_metal", "#16191E")
WHITE_PAINT = ("painted_metal", "#ECEEF2")
TRIM_DARK = ("plastic", "#23272E")
WELL_DARK = ("plastic", "#0E1013")
CHROME = ("chrome", "#CFD6DF")
GLASS = ("glass", "#243648")
HEADLAMP = ("light", "#EEF4FA")
AMBER = ("light", "#E88B1C")
TAILLAMP = ("light", "#C42222")
LIGHT_RED = ("light", "#E02028")
LIGHT_BLUE = ("light", "#1C6CE8")
TIRE = ("rubber", "#1B1E22")
STEELIE = ("painted_metal", "#121418")

WHEEL_D = 680
WHEEL_R = WHEEL_D // 2
WHEEL_W = 230
AXLE_Y_FRONT = -1460
AXLE_Y_REAR = 1420
TRACK_X = 810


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
    rim = s3d.at(s3d.material(s3d.cylinder(f"{tag}_steelie", 430, 14), *STEELIE), x=x_in + side * (WHEEL_W - 10), y=wy, z=WHEEL_R, ry=ry)
    cap = s3d.at(s3d.material(s3d.cylinder(f"{tag}_hubcap", 180, 16), *CHROME), x=x_in + side * (WHEEL_W + 4), y=wy, z=WHEEL_R, ry=ry)
    return s3d.group(tag, tire_main, sh_in, sh_out, rim, cap)


def build():
    s3d.facets(16)
    parts = []

    # 1. Full-size black interceptor lower body (y = -2540 .. +2560)
    stations = [
        (-2540, _hull_section(1620, 1740, 1620, 225, 495, 730)),
        (-2180, _hull_section(1740, 1880, 1750, 195, 535, 800)),
        (-1460, _hull_section(1780, 1910, 1790, 185, 550, 860)),
        (-850,  _hull_section(1780, 1920, 1800, 185, 560, 890)),
        (1260,  _hull_section(1780, 1920, 1800, 185, 560, 890)),
        (1580,  _hull_section(1760, 1900, 1770, 195, 555, 880)),
        (2560,  _hull_section(1640, 1780, 1660, 245, 545, 835)),
    ]
    hull = s3d.material(s3d.loft("cruiser_hull", *[s3d.at(s, y=yv, z=0, rx=90) for yv, s in stations]), *BLACK_PAINT)

    # Cut wheel wells + dark liners
    arch_prof = s3d.poly([(-405, -240), (405, -240), (405, 65), (265, 372), (-265, 372), (-405, 65)])
    liner_prof = s3d.poly([(-390, -140), (390, -140), (390, 58), (252, 355), (-252, 355), (-390, 58)])
    cutters, liners = [], []
    for tag, sx, wy in (("fl", 1, AXLE_Y_FRONT), ("fr", -1, AXLE_Y_FRONT), ("rl", 1, AXLE_Y_REAR), ("rr", -1, AXLE_Y_REAR)):
        cutters.append(s3d.at(s3d.extrude(f"arch_cut_{tag}", arch_prof, 380), x=sx * 640, y=wy, z=WHEEL_R, rx=90, rz=90 if sx > 0 else -90))
        ln = s3d.material(s3d.extrude(f"well_liner_{tag}", liner_prof, 24), *WELL_DARK)
        liners.append(s3d.at(ln, x=sx * 640, y=wy, z=WHEEL_R, rx=90, rz=90 if sx > 0 else -90))
    hull = s3d.cut(hull, *cutters)
    parts.append(hull)
    parts.append(s3d.group("wheel_wells", *liners))

    # Panda livery white front & rear door panels
    livery = []
    for k, sx in enumerate((1, -1)):
        door_skin = s3d.material(s3d.at(s3d.box(f"panda_doors_{k}", 24, 1840, 620), x=sx * 956, y=80, z=240), *WHITE_PAINT)
        livery.append(door_skin)
    parts.append(s3d.group("police_livery", *livery))

    # 2. White panda-roof 6-window greenhouse (z = 890 .. 1440)
    side_cab = s3d.at(
        s3d.extrude("cab_side", s3d.poly([(-850, 0), (1250, 0), (750, 550), (-270, 550)]), 1800, both=True),
        z=890, rx=90, rz=90,
    )
    front_cab = s3d.at(
        s3d.extrude("cab_front", s3d.poly([(-875, 0), (875, 0), (715, 550), (-715, 550)]), 2400, both=True),
        y=200, z=890, rx=90,
    )
    cab_shell = s3d.material(s3d.intersect(side_cab, front_cab), *WHITE_PAINT)

    wf_cut = s3d.at(s3d.extrude("wcut_f", s3d.poly([(-750, 42), (105, 42), (105, 492), (-225, 492)]), 1900, both=True), z=890, rx=90, rz=90)
    wr_cut = s3d.at(s3d.extrude("wcut_r", s3d.poly([(165, 42), (735, 42), (645, 492), (165, 492)]), 1900, both=True), z=890, rx=90, rz=90)
    wo_cut = s3d.at(s3d.extrude("wcut_o", s3d.poly([(795, 42), (1140, 42), (720, 475), (695, 492)]), 1900, both=True), z=890, rx=90, rz=90)
    ws_cut = s3d.at(s3d.extrude("wcut_ws", s3d.poly([(-755, 42), (755, 42), (625, 492), (-625, 492)]), 2400, both=True), y=200, z=890, rx=90)
    cab_frame = s3d.cut(cab_shell, wf_cut, wr_cut, wo_cut, ws_cut)

    g_side = s3d.at(s3d.extrude("glass_side", s3d.poly([(-822, 20), (1222, 20), (732, 515), (-252, 515)]), 1760, both=True), z=890, rx=90, rz=90)
    g_front = s3d.at(s3d.extrude("glass_front", s3d.poly([(-850, 20), (850, 20), (694, 515), (-694, 515)]), 2360, both=True), y=200, z=890, rx=90)
    glass_core = s3d.material(s3d.intersect(g_side, g_front), *GLASS)
    parts.extend([cab_frame, glass_core])

    # 3. Police equipment: red/blue rooftop lightbar, heavy front push-bar, A-pillar spotlight, antenna
    police_eq = []
    # Rooftop strobe lightbar (z = 1440 .. 1590)
    lb_base = s3d.material(s3d.at(s3d.box("lightbar_base", 1180, 240, 32), y=120, z=1458), *TRIM_DARK)
    lb_mid = s3d.material(s3d.at(s3d.box("lightbar_siren", 240, 230, 100), y=120, z=1490), *WHITE_PAINT)
    lb_red = s3d.material(s3d.at(s3d.box("lightbar_red", 460, 235, 100), x=355, y=120, z=1490), *LIGHT_RED)
    lb_blue = s3d.material(s3d.at(s3d.box("lightbar_blue", 460, 235, 100), x=-355, y=120, z=1490), *LIGHT_BLUE)
    police_eq.extend([lb_base, lb_mid, lb_red, lb_blue])
    for k, sx in enumerate((1, -1)):
        foot = s3d.material(s3d.at(s3d.box(f"lightbar_foot_{k}", 60, 120, 40), x=sx * 520, y=120, z=1432), *TRIM_DARK)
        police_eq.append(foot)

    # Heavy front steel push-bumper (extends to y = -2660)
    for k, sx in enumerate((1, -1)):
        upright = s3d.material(s3d.at(s3d.box(f"pushbar_upright_{k}", 56, 130, 520), x=sx * 365, y=-2595, z=250), *TRIM_DARK)
        police_eq.append(upright)
    pb_top = s3d.material(s3d.at(s3d.box("pushbar_top", 780, 62, 56), y=-2628, z=680), *TRIM_DARK)
    pb_mid = s3d.material(s3d.at(s3d.box("pushbar_mid", 780, 62, 56), y=-2628, z=480), *TRIM_DARK)
    police_eq.extend([pb_top, pb_mid])

    # Driver-side A-pillar spotlight + trunk radio whip antenna
    spot_arm = s3d.material(s3d.at(s3d.box("spotlight_arm", 110, 32, 32), x=855, y=-750, z=970), *CHROME)
    spot_can = s3d.material(s3d.at(s3d.cylinder("spotlight_housing", 135, 95), x=925, y=-775, z=995, rx=90), *BLACK_PAINT)
    spot_lens = s3d.material(s3d.at(s3d.cylinder("spotlight_lens", 115, 18), x=925, y=-826, z=995, rx=90), *HEADLAMP)
    ant_base = s3d.material(s3d.at(s3d.cylinder("antenna_base", 38, 28), x=-620, y=2140, z=845), *CHROME)
    ant_whip = s3d.material(s3d.at(s3d.cylinder("antenna_whip", 10, 720), x=-620, y=2140, z=870), *CHROME)
    police_eq.extend([spot_arm, spot_can, spot_lens, ant_base, ant_whip])
    parts.append(s3d.group("police_equipment", *police_eq))

    # 4. Bumpers, mirrors, handles, dual exhaust
    trim = []
    f_bmp = s3d.material(s3d.at(s3d.box("front_bumper", 1780, 140, 185), y=-2550, z=235), *TRIM_DARK)
    r_bmp = s3d.material(s3d.at(s3d.box("rear_bumper", 1780, 145, 190), y=2588, z=250), *TRIM_DARK)
    trim.extend([f_bmp, r_bmp])
    for k, sx in enumerate((1, -1)):
        m_st = s3d.material(s3d.at(s3d.box(f"mirror_stalk_{k}", 58, 42, 34), x=sx * 865, y=-630, z=925), *TRIM_DARK)
        m_hd = s3d.material(s3d.at(s3d.box(f"mirror_head_{k}", 105, 92, 110), x=sx * 932, y=-620, z=900), *BLACK_PAINT)
        dh_f = s3d.material(s3d.at(s3d.box(f"handle_f_{k}", 20, 130, 30), x=sx * 968, y=-20, z=775), *TRIM_DARK)
        dh_r = s3d.material(s3d.at(s3d.box(f"handle_r_{k}", 20, 130, 30), x=sx * 968, y=620, z=775), *TRIM_DARK)
        exh = s3d.material(s3d.at(s3d.cylinder(f"exhaust_{k}", 68, 160), x=sx * 540, y=2490, z=230, rx=90), *CHROME)
        trim.extend([m_st, m_hd, dh_f, dh_r, exh])
    parts.append(s3d.group("bumpers_and_trim", *trim))

    # 5. Grille, headlamps, amber corners, vertical taillights
    fascia = []
    g_back = s3d.material(s3d.at(s3d.box("grille_backing", 780, 28, 195), y=-2548, z=480), *WELL_DARK)
    fascia.append(g_back)
    for i, sz in enumerate((515, 558, 600, 642)):
        slat = s3d.material(s3d.at(s3d.box(f"grille_slat_{i}", 760, 18, 12), y=-2556, z=sz), *CHROME)
        fascia.append(slat)
    for k, sx in enumerate((1, -1)):
        hl = s3d.material(s3d.at(s3d.box(f"headlamp_{k}", 250, 34, 138), x=sx * 560, y=-2542, z=495), *HEADLAMP)
        amb = s3d.material(s3d.at(s3d.box(f"corner_amber_{k}", 105, 80, 138), x=sx * 750, y=-2515, z=495), *AMBER)
        tl = s3d.material(s3d.at(s3d.box(f"taillamp_{k}", 140, 60, 250), x=sx * 750, y=2550, z=515), *TAILLAMP)
        fascia.extend([hl, amb, tl])
    parts.append(s3d.group("lighting_and_grille", *fascia))

    # 6. Four fleet steelie wheels
    for tag, sx, wy in (("wheel_fl", 1, AXLE_Y_FRONT), ("wheel_fr", -1, AXLE_Y_FRONT), ("wheel_rl", 1, AXLE_Y_REAR), ("wheel_rr", -1, AXLE_Y_REAR)):
        parts.append(_make_wheel(tag, sx, wy))

    return s3d.assembly("mashup_driver2_police_cruiser", *parts)


if __name__ == "__main__":
    s3d.export(build(), "mashup_driver2_police_cruiser.glb")
