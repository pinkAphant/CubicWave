"""The Long Drive rusty Soviet Lada-style station wagon: 1640 x 4160 x 1620 mm.

Authored in sand3d mm Z-up with nose at -Y (-2080) and tail at +Y (+2080),
seated on tire contact at Z = 0. Sun-bleached teal boxy 2-box estate with rust-patched
hood and fender accents, thin chrome bumpers, twin round headlamps, narrow steelies,
and a tubular roof luggage rack carrying a strapped spare wheel and red jerrycan.
"""
import sand3d as s3d

BODY_TEAL = ("painted_metal", "#5C8D89")
RUST_PATCH = ("painted_metal", "#7C3F23")
TRIM_DARK = ("plastic", "#232528")
WELL_DARK = ("plastic", "#101214")
CHROME = ("chrome", "#C6CCD2")
STEELIE = ("painted_metal", "#5A5550")
GLASS = ("glass", "#344955")
HEADLAMP = ("light", "#F5ECCD")
AMBER = ("light", "#E0841A")
TAILLAMP = ("light", "#B82220")
JERRY_RED = ("painted_metal", "#A8241C")
TIRE = ("rubber", "#1E2022")

WHEEL_D = 600
WHEEL_R = WHEEL_D // 2
WHEEL_W = 185
AXLE_Y_FRONT = -1240
AXLE_Y_REAR = 1220
TRACK_X = 695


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

    tire_main = s3d.at(s3d.material(s3d.cylinder(f"{tag}_tire", WHEEL_D, WHEEL_W - 20), *TIRE), x=x_in + side * 10, y=wy, z=WHEEL_R, ry=ry)
    sh_in = s3d.at(s3d.material(s3d.cylinder(f"{tag}_shin", WHEEL_D - 36, 10), *TIRE), x=x_in, y=wy, z=WHEEL_R, ry=ry)
    sh_out = s3d.at(s3d.material(s3d.cylinder(f"{tag}_shout", WHEEL_D - 36, 10), *TIRE), x=x_in + side * (WHEEL_W - 10), y=wy, z=WHEEL_R, ry=ry)
    rim = s3d.at(s3d.material(s3d.cylinder(f"{tag}_steelie", 365, 14), *STEELIE), x=x_in + side * (WHEEL_W - 10), y=wy, z=WHEEL_R, ry=ry)
    cap = s3d.at(s3d.material(s3d.cylinder(f"{tag}_hubcap", 168, 16), *CHROME), x=x_in + side * (WHEEL_W + 4), y=wy, z=WHEEL_R, ry=ry)
    return s3d.group(tag, tire_main, sh_in, sh_out, rim, cap)


def build():
    s3d.facets(16)
    parts = []

    # 1. Boxy Soviet estate lower body (y = -2020 .. +2020)
    stations = [
        (-2020, _hull_section(1480, 1580, 1520, 235, 510, 770)),
        (-1680, _hull_section(1540, 1630, 1580, 225, 535, 815)),
        (-1240, _hull_section(1560, 1640, 1600, 225, 545, 835)),
        (-860,  _hull_section(1560, 1640, 1600, 225, 550, 845)),
        (1220,  _hull_section(1560, 1640, 1600, 225, 550, 845)),
        (2020,  _hull_section(1520, 1600, 1560, 250, 540, 835)),
    ]
    hull = s3d.material(s3d.loft("lada_hull", *[s3d.at(s, y=yv, z=0, rx=90) for yv, s in stations]), *BODY_TEAL)

    # Cut wheel wells + liners
    arch_prof = s3d.poly([(-350, -220), (350, -220), (350, 52), (228, 336), (-228, 336), (-350, 52)])
    liner_prof = s3d.poly([(-338, -130), (338, -130), (338, 46), (216, 322), (-216, 322), (-338, 46)])
    cutters, liners = [], []
    for tag, sx, wy in (("fl", 1, AXLE_Y_FRONT), ("fr", -1, AXLE_Y_FRONT), ("rl", 1, AXLE_Y_REAR), ("rr", -1, AXLE_Y_REAR)):
        cutters.append(s3d.at(s3d.extrude(f"arch_cut_{tag}", arch_prof, 310), x=sx * 555, y=wy, z=WHEEL_R, rx=90, rz=90 if sx > 0 else -90))
        ln = s3d.material(s3d.extrude(f"well_liner_{tag}", liner_prof, 22), *WELL_DARK)
        liners.append(s3d.at(ln, x=sx * 555, y=wy, z=WHEEL_R, rx=90, rz=90 if sx > 0 else -90))
    hull = s3d.cut(hull, *cutters)
    parts.append(hull)
    parts.append(s3d.group("wheel_wells", *liners))

    # Mismatched rusty replacement hood panel & rusty rocker patches
    rust_parts = [
        s3d.material(s3d.at(s3d.box("rusty_hood_panel", 1360, 1080, 26), y=-1460, z=816, rx=3), *RUST_PATCH),
        s3d.material(s3d.at(s3d.box("rust_patch_fl", 22, 620, 260), x=812, y=-1320, z=480), *RUST_PATCH),
        s3d.material(s3d.at(s3d.box("rust_patch_rr", 22, 540, 220), x=-812, y=1560, z=460), *RUST_PATCH),
    ]
    parts.append(s3d.group("rust_patches", *rust_parts))

    # 2. Boxy 6-window estate wagon greenhouse (z = 845 .. 1440)
    side_cab = s3d.at(
        s3d.extrude("cab_side", s3d.poly([(-860, 0), (1990, 0), (1860, 595), (-460, 595)]), 1600, both=True),
        z=845, rx=90, rz=90,
    )
    front_cab = s3d.at(
        s3d.extrude("cab_front", s3d.poly([(-770, 0), (770, 0), (685, 595), (-685, 595)]), 3050, both=True),
        y=565, z=845, rx=90,
    )
    cab_shell = s3d.material(s3d.intersect(side_cab, front_cab), *BODY_TEAL)

    w1_cut = s3d.at(s3d.extrude("wcut_1", s3d.poly([(-760, 38), (110, 38), (110, 530), (-415, 530)]), 1720, both=True), z=845, rx=90, rz=90)
    w2_cut = s3d.at(s3d.extrude("wcut_2", s3d.poly([(175, 38), (940, 38), (940, 530), (175, 530)]), 1720, both=True), z=845, rx=90, rz=90)
    w3_cut = s3d.at(s3d.extrude("wcut_3", s3d.poly([(1015, 38), (1860, 38), (1770, 530), (1015, 530)]), 1720, both=True), z=845, rx=90, rz=90)
    ws_cut = s3d.at(s3d.extrude("wcut_ws", s3d.poly([(-665, 38), (665, 38), (595, 530), (-595, 530)]), 3050, both=True), y=565, z=845, rx=90)
    cab_frame = s3d.cut(cab_shell, w1_cut, w2_cut, w3_cut, ws_cut)

    g_side = s3d.at(s3d.extrude("glass_side", s3d.poly([(-835, 18), (1962, 18), (1838, 565), (-440, 565)]), 1560, both=True), z=845, rx=90, rz=90)
    g_front = s3d.at(s3d.extrude("glass_front", s3d.poly([(-746, 18), (746, 18), (664, 565), (-664, 565)]), 2990, both=True), y=565, z=845, rx=90)
    glass_core = s3d.material(s3d.intersect(g_side, g_front), *GLASS)
    parts.extend([cab_frame, glass_core])

    # 3. Roof luggage rack with strapped spare wheel + red jerrycan (reaches z = 1620 mm)
    rack = []
    for k, sx in enumerate((1, -1)):
        side_bar = s3d.material(s3d.at(s3d.box(f"rack_side_{k}", 28, 1820, 28), x=sx * 620, y=680, z=1530), *CHROME)
        rack.append(side_bar)
        for f_idx, fy in enumerate((-120, 680, 1480)):
            foot = s3d.material(s3d.at(s3d.box(f"rack_foot_{k}_{f_idx}", 26, 36, 95), x=sx * 620, y=fy, z=1438), *TRIM_DARK)
            rack.append(foot)
    for c_idx, cy in enumerate((-220, 140, 500, 860, 1220, 1580)):
        slat = s3d.material(s3d.at(s3d.box(f"rack_slat_{c_idx}", 1240, 24, 20), y=cy, z=1485), *CHROME)
        rack.append(slat)

    # Spare wheel lying flat on roof rack + red Long Drive jerrycan
    sp_t = s3d.material(s3d.at(s3d.cylinder("roof_spare_tire", 580, 175), x=-220, y=380, z=1505), *TIRE)
    sp_r = s3d.material(s3d.at(s3d.cylinder("roof_spare_rim", 340, 185), x=-220, y=380, z=1500), *RUST_PATCH)
    jcan = s3d.material(s3d.at(s3d.box("roof_jerrycan", 170, 340, 440), x=320, y=1080, z=1498, rx=90), *JERRY_RED)
    jcap = s3d.material(s3d.at(s3d.cylinder("roof_jerry_cap", 46, 34), x=320, y=890, z=1595, rx=-90), *CHROME)
    rack.extend([sp_t, sp_r, jcan, jcap])
    parts.append(s3d.group("roof_rack_cargo", *rack))

    # 4. Thin chrome Soviet bumpers (Y = -2080 .. +2080) with rubber overriders, mirrors, handles
    trim = []
    f_bmp = s3d.material(s3d.at(s3d.box("front_bumper", 1620, 95, 90), y=-2032, z=325), *CHROME)
    r_bmp = s3d.material(s3d.at(s3d.box("rear_bumper", 1620, 95, 90), y=2032, z=335), *CHROME)
    trim.extend([f_bmp, r_bmp])
    for k, sx in enumerate((1, -1)):
        fo = s3d.material(s3d.at(s3d.box(f"f_overrider_{k}", 52, 65, 165), x=sx * 430, y=-2052, z=285), *TRIM_DARK)
        ro = s3d.material(s3d.at(s3d.box(f"r_overrider_{k}", 52, 65, 165), x=sx * 430, y=2052, z=295), *TRIM_DARK)
        m_st = s3d.material(s3d.at(s3d.box(f"mirror_stalk_{k}", 48, 22, 22), x=sx * 780, y=-680, z=875), *CHROME)
        m_hd = s3d.material(s3d.at(s3d.box(f"mirror_head_{k}", 90, 42, 72), x=sx * 825, y=-675, z=870), *CHROME)
        dh_f = s3d.material(s3d.at(s3d.box(f"handle_f_{k}", 16, 110, 24), x=sx * 795, y=40, z=765), *CHROME)
        dh_r = s3d.material(s3d.at(s3d.box(f"handle_r_{k}", 16, 110, 24), x=sx * 795, y=820, z=765), *CHROME)
        trim.extend([fo, ro, m_st, m_hd, dh_f, dh_r])
    exh = s3d.material(s3d.at(s3d.cylinder("exhaust_pipe", 54, 150), x=-440, y=1970, z=235, rx=90), *RUST_PATCH)
    trim.append(exh)
    parts.append(s3d.group("bumpers_and_trim", *trim))

    # 5. Classic Lada slatted grille, dual round headlamps, rectangular taillights
    fascia = []
    g_back = s3d.material(s3d.at(s3d.box("grille_backing", 1480, 28, 220), y=-2028, z=535), *WELL_DARK)
    fascia.append(g_back)
    for i, sz in enumerate((565, 610, 655, 700)):
        slat = s3d.material(s3d.at(s3d.box(f"grille_slat_{i}", 840, 16, 12), y=-2038, z=sz), *CHROME)
        fascia.append(slat)

    for k, sx in enumerate((1, -1)):
        hl = s3d.material(s3d.at(s3d.cylinder(f"headlamp_{k}", 185, 36), x=sx * 575, y=-2020, z=645, rx=90), *HEADLAMP)
        amb = s3d.material(s3d.at(s3d.box(f"turn_amber_{k}", 145, 28, 42), x=sx * 575, y=-2032, z=485), *AMBER)
        tl = s3d.material(s3d.at(s3d.box(f"taillamp_{k}", 115, 48, 235), x=sx * 705, y=2022, z=555), *TAILLAMP)
        fascia.extend([hl, amb, tl])
    parts.append(s3d.group("lighting_and_grille", *fascia))

    # 6. Four narrow steelie wheels
    for tag, sx, wy in (("wheel_fl", 1, AXLE_Y_FRONT), ("wheel_fr", -1, AXLE_Y_FRONT), ("wheel_rl", 1, AXLE_Y_REAR), ("wheel_rr", -1, AXLE_Y_REAR)):
        parts.append(_make_wheel(tag, sx, wy))

    return s3d.assembly("mashup_lada_wagon", *parts)


if __name__ == "__main__":
    s3d.export(build(), "mashup_lada_wagon.glb")
