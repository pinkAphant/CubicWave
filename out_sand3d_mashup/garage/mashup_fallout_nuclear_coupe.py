"""Fallout retro-futuristic 1950s atomic bubbletop coupe: 2020 x 5200 x 1410 mm.

Authored in sand3d mm Z-up with nose at -Y (-2600) and tail at +Y (+2600),
seated on tire contact at Z = 0. Chryslus-inspired nuclear coupe in turquoise
and cream two-tone with panoramic bubble canopy, sweeping jet-age tailfins,
chrome Dagmar bullet bumpers, central rear atomic turbine exhaust, and whitewalls.
"""
import sand3d as s3d

BODY_TEAL = ("painted_metal", "#2E9E9B")
CREAM_TRIM = ("painted_metal", "#EAE0C8")
CHROME = ("chrome", "#D8DEE6")
WELL_DARK = ("plastic", "#0E1013")
GLASS = ("glass", "#4CA6B8")
HEADLAMP = ("light", "#F5F2DC")
REACTOR_GLOW = ("light", "#44F0E0")
TAILLAMP = ("light", "#E02626")
TIRE = ("rubber", "#1B1E22")
WHITEWALL = ("rubber", "#EAE6DC")

WHEEL_D = 680
WHEEL_R = WHEEL_D // 2
WHEEL_W = 230
AXLE_Y_FRONT = -1480
AXLE_Y_REAR = 1380
TRACK_X = 835


def _hull_section(w_bot: int, w_waist: int, w_top: int, z_bot: int, z_waist: int, z_top: int):
    hb, hw, ht = w_bot // 2, w_waist // 2, w_top // 2
    return s3d.poly([
        (-hb, z_bot), (hb, z_bot), (hw, z_waist),
        (ht, z_top), (-ht, z_top), (-hw, z_waist),
    ])


def _make_whitewall_wheel(tag: str, side: int, wy: int):
    cx = side * TRACK_X
    ry = 90 if side > 0 else -90
    x_in = cx - side * (WHEEL_W // 2)

    tire_main = s3d.at(s3d.material(s3d.cylinder(f"{tag}_tire", WHEEL_D, WHEEL_W - 22), *TIRE), x=x_in + side * 11, y=wy, z=WHEEL_R, ry=ry)
    sh_in = s3d.at(s3d.material(s3d.cylinder(f"{tag}_shin", WHEEL_D - 40, 11), *TIRE), x=x_in, y=wy, z=WHEEL_R, ry=ry)
    sh_out = s3d.at(s3d.material(s3d.cylinder(f"{tag}_shout", WHEEL_D - 40, 11), *TIRE), x=x_in + side * (WHEEL_W - 11), y=wy, z=WHEEL_R, ry=ry)
    ww = s3d.at(s3d.material(s3d.cylinder(f"{tag}_whitewall", 545, 10), *WHITEWALL), x=x_in + side * (WHEEL_W - 6), y=wy, z=WHEEL_R, ry=ry)
    hub = s3d.at(s3d.material(s3d.cylinder(f"{tag}_hubcap", 390, 18), *CHROME), x=x_in + side * (WHEEL_W - 2), y=wy, z=WHEEL_R, ry=ry)
    spinner = s3d.at(s3d.material(s3d.cone(f"{tag}_spinner", 120, 20, 48), *CHROME), x=x_in + side * (WHEEL_W + 14), y=wy, z=WHEEL_R, ry=ry)
    return s3d.group(tag, tire_main, sh_in, sh_out, ww, hub, spinner)


def build():
    s3d.facets(16)
    parts = []

    # 1. Sweeping 1950s jet-age fuselage body (y = -2460 .. +2480)
    stations = [
        (-2460, _hull_section(1640, 1840, 1700, 235, 515, 735)),
        (-2020, _hull_section(1800, 1960, 1840, 200, 560, 815)),
        (-1480, _hull_section(1840, 2000, 1880, 190, 580, 860)),
        (-680,  _hull_section(1860, 2020, 1900, 190, 590, 880)),
        (820,   _hull_section(1860, 2020, 1900, 195, 595, 885)),
        (1480,  _hull_section(1820, 1990, 1860, 210, 590, 875)),
        (2480,  _hull_section(1660, 1860, 1740, 260, 575, 835)),
    ]
    hull = s3d.material(s3d.loft("nuclear_hull", *[s3d.at(s, y=yv, z=0, rx=90) for yv, s in stations]), *BODY_TEAL)

    # Cut wheel wells + dark liners (rear partially skirted for 50s look)
    arch_f = s3d.poly([(-400, -240), (400, -240), (400, 62), (260, 368), (-260, 368), (-400, 62)])
    arch_r = s3d.poly([(-400, -240), (400, -240), (400, 10), (260, 240), (-260, 240), (-400, 10)])
    liner_prof = s3d.poly([(-385, -140), (385, -140), (385, 52), (248, 350), (-248, 350), (-385, 52)])
    cutters, liners = [], []
    for tag, sx, wy, ap in (("fl", 1, AXLE_Y_FRONT, arch_f), ("fr", -1, AXLE_Y_FRONT, arch_f), ("rl", 1, AXLE_Y_REAR, arch_r), ("rr", -1, AXLE_Y_REAR, arch_r)):
        cutters.append(s3d.at(s3d.extrude(f"arch_cut_{tag}", ap, 390), x=sx * 660, y=wy, z=WHEEL_R, rx=90, rz=90 if sx > 0 else -90))
        ln = s3d.material(s3d.extrude(f"well_liner_{tag}", liner_prof, 24), *WELL_DARK)
        liners.append(s3d.at(ln, x=sx * 660, y=wy, z=WHEEL_R, rx=90, rz=90 if sx > 0 else -90))
    hull = s3d.cut(hull, *cutters)
    parts.append(hull)
    parts.append(s3d.group("wheel_wells", *liners))

    # 2. Panoramic transparent atomic bubbletop canopy (z = 860 .. 1410) + chrome spine
    bubble_base = s3d.material(s3d.at(s3d.box("canopy_coaming", 1560, 2020, 46), y=80, z=860), *CREAM_TRIM)
    dome_s = s3d.material(s3d.at(s3d.dome("bubble_canopy", 1480, 530), y=40, z=880), *GLASS)
    dome_scale = s3d.scale(dome_s, (1.0, 1.32, 1.0))
    roll_arch = s3d.material(s3d.at(s3d.box("canopy_chrome_arch", 1520, 52, 42), y=240, z=1345), *CHROME)
    parts.append(s3d.group("bubble_canopy_group", bubble_base, dome_scale, roll_arch))

    # 3. Sweeping jet-age rear tailfins + cream side spears + hood atomic scoop
    fins = []
    fin_prof = s3d.poly([
        (640, 860),
        (2460, 825),
        (2560, 1280),
        (1940, 1220),
        (1120, 1020),
    ])
    for k, sx in enumerate((1, -1)):
        fin = s3d.material(s3d.extrude(f"tailfin_{k}", fin_prof, 64, both=True), *BODY_TEAL)
        fin = s3d.at(fin, x=sx * 850, rx=90, rz=90)
        fin_trim = s3d.material(s3d.at(s3d.box(f"fin_chrome_{k}", 74, 1520, 24), x=sx * 850, y=1840, z=1215, rx=-8), *CHROME)
        spear = s3d.material(s3d.at(s3d.box(f"side_spear_{k}", 28, 3420, 130), x=sx * 1002, y=40, z=540), *CREAM_TRIM)
        spear_chr = s3d.material(s3d.at(s3d.box(f"side_chrome_{k}", 34, 3440, 22), x=sx * 1005, y=40, z=610), *CHROME)
        fins.extend([fin, fin_trim, spear, spear_chr])

    # Hood chrome jet ornament & atomic air scoop
    scoop = s3d.material(s3d.at(s3d.box("hood_scoop", 460, 920, 75), y=-1540, z=845, rx=4), *CREAM_TRIM)
    scoop_in = s3d.material(s3d.at(s3d.box("hood_scoop_mouth", 380, 42, 48), y=-1990, z=840), *WELL_DARK)
    fins.extend([scoop, scoop_in])
    parts.append(s3d.group("jet_age_styling", *fins))

    # 4. Massive chrome Dagmar bullet bumpers (Y = -2600 .. +2600) & rear atomic turbine exhaust
    chrome_hw = []
    f_bmp = s3d.material(s3d.at(s3d.box("front_chrome_bumper", 1920, 165, 195), y=-2495, z=255), *CHROME)
    r_bmp = s3d.material(s3d.at(s3d.box("rear_chrome_bumper", 1900, 155, 190), y=2505, z=275), *CHROME)
    chrome_hw.extend([f_bmp, r_bmp])
    for k, sx in enumerate((1, -1)):
        dagmar = s3d.material(s3d.at(s3d.cone(f"dagmar_bullet_{k}", 165, 42, 160), x=sx * 520, y=-2440, z=355, rx=90), *CHROME)
        chrome_hw.append(dagmar)

    # Central nuclear jet-turbine exhaust + glowing coolant core
    turb_outer = s3d.material(s3d.at(s3d.cylinder("atomic_turbine_outer", 440, 260), y=2340, z=535, rx=90), *CHROME)
    turb_core = s3d.material(s3d.at(s3d.cylinder("atomic_turbine_glow", 320, 48), y=2565, z=535, rx=90), *REACTOR_GLOW)
    chrome_hw.extend([turb_outer, turb_core])
    parts.append(s3d.group("chrome_and_turbine", *chrome_hw))

    # 5. Chrome tooth grille, quad hooded round headlamps, rocket-pod taillights
    fascia = []
    g_void = s3d.material(s3d.at(s3d.box("grille_void", 1180, 32, 195), y=-2468, z=485), *WELL_DARK)
    fascia.append(g_void)
    for i in range(7):
        gx = -480 + i * 160
        tooth = s3d.material(s3d.at(s3d.box(f"grille_tooth_{i}", 34, 38, 175), x=gx, y=-2480, z=495), *CHROME)
        fascia.append(tooth)

    for k, sx in enumerate((1, -1)):
        hl_out = s3d.material(s3d.at(s3d.cylinder(f"headlamp_out_{k}", 170, 42), x=sx * 760, y=-2455, z=585, rx=90), *HEADLAMP)
        hl_in = s3d.material(s3d.at(s3d.cylinder(f"headlamp_in_{k}", 145, 42), x=sx * 585, y=-2462, z=585, rx=90), *HEADLAMP)
        bezel = s3d.material(s3d.at(s3d.cylinder(f"tail_rocket_{k}", 190, 140), x=sx * 795, y=2455, z=710, rx=90), *CHROME)
        tl = s3d.material(s3d.at(s3d.cylinder(f"taillamp_{k}", 148, 32), x=sx * 795, y=2578, z=710, rx=90), *TAILLAMP)
        fascia.extend([hl_out, hl_in, bezel, tl])
    parts.append(s3d.group("lighting_and_grille", *fascia))

    # 6. Four wide whitewall wheels with chrome spinner hubcaps
    for tag, sx, wy in (("wheel_fl", 1, AXLE_Y_FRONT), ("wheel_fr", -1, AXLE_Y_FRONT), ("wheel_rl", 1, AXLE_Y_REAR), ("wheel_rr", -1, AXLE_Y_REAR)):
        parts.append(_make_whitewall_wheel(tag, sx, wy))

    return s3d.assembly("mashup_fallout_nuclear_coupe", *parts)


if __name__ == "__main__":
    s3d.export(build(), "mashup_fallout_nuclear_coupe.glb")
