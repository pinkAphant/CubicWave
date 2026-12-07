"""1998 full-size V8 4-door fleet sedan (Crown Victoria P71): 1980 x 5380 x 1440 mm.

Authored in sand3d mm Z-up with nose at -Y (-2690) and tail at +Y (+2690) so
export_khr.py's Rx(-90) maps nose -> +Z forward (EcctrlVehicle bodyZAxis),
width -> +-X (1.98 m), roof -> +Y (1.44 m), floor at Y = 0.

Station-lofted 3-box coachwork with polygonal wheel arches cut high to z = 740 mm
around d = 680 mm fleet steelies (hub z = 340 mm, rocker sill z = 180 mm — zero
monster-truck stilts), tumblehome 6-window greenhouse, slatted chrome grille,
rectangular halogen headlamps with wraparound amber corners, and chrome center caps.
"""
import sand3d as s3d

BLACK_PAINT = ("painted_metal", "#171A1F")
TRIM_DARK = ("plastic", "#252930")
WELL_DARK = ("plastic", "#0E1013")
CHROME = ("chrome", "#CFD5DD")
GLASS = ("glass", "#2A3D4F")
HEADLAMP = ("light", "#EDF3FA")
AMBER = ("light", "#E88B1C")
TAILLAMP = ("light", "#BD2020")
TIRE = ("rubber", "#1D2024")
STEELIE = ("painted_metal", "#121418")

WHEEL_D = 680
WHEEL_R = WHEEL_D // 2
WHEEL_W = 230
AXLE_Y_FRONT = -1480
AXLE_Y_REAR = 1430
TRACK_X = 810

PIECE_META = {
    "dynamic_root": True,
    "colliderMode": "box",
}


def _hull_section(w_bot: int, w_waist: int, w_top: int, z_bot: int, z_waist: int, z_top: int):
    """6-point YZ-normal cross-section with rocker tuck and tumblehome waist."""
    hb, hw, ht = w_bot // 2, w_waist // 2, w_top // 2
    return s3d.poly([
        (-hb, z_bot),
        (hb, z_bot),
        (hw, z_waist),
        (ht, z_top),
        (-ht, z_top),
        (-hw, z_waist),
    ])


def _build_wheel(tag: str, side: int, wy: int):
    """16-facet fleet tire + recessed black steelie + silver dog-dish center cap."""
    # Build upright along +Z (z=0 inner face -> z=WHEEL_W outer face), then orient to +-X.
    tire = s3d.material(s3d.cylinder(f"{tag}_tire", WHEEL_D, WHEEL_W - 20), *TIRE)
    tire = s3d.at(tire, z=10)

    # Sidewall bevel rings give a chunky Dreamcast tire shoulder without coplanar faces
    inner_sh = s3d.material(s3d.cylinder(f"{tag}_sh_in", WHEEL_D - 36, 10), *TIRE)
    outer_sh = s3d.material(s3d.at(s3d.cylinder(f"{tag}_sh_out", WHEEL_D - 36, 10), z=WHEEL_W - 10), *TIRE)

    rim = s3d.material(s3d.at(s3d.cylinder(f"{tag}_rim", 420, 16), z=WHEEL_W - 22), *STEELIE)
    cap = s3d.material(s3d.at(s3d.cylinder(f"{tag}_cap", 176, 18), z=WHEEL_W - 6), *CHROME)

    ry = 90 if side > 0 else -90
    wx = side * (TRACK_X - WHEEL_W // 2)
    placed = [
        s3d.at(p, x=wx + (side * z_off if False else 0), y=wy, z=WHEEL_R, ry=ry)
        for p, z_off in ((tire, 0), (inner_sh, 0), (outer_sh, 0), (rim, 0), (cap, 0))
    ]
    # Note: at(..., ry=+-90) rotates each part around its own base; build as a single-origin stack first:
    return placed


def _make_wheel_group(tag: str, side: int, wy: int):
    """Place tire, steelie dish, and chrome center cap cleanly along +-X at z = WHEEL_R."""
    cx = side * TRACK_X
    # Cylinder along Z rotated ry=90 spans X from x to x + h; ry=-90 spans X from x - h to x.
    ry = 90 if side > 0 else -90
    x_inner = cx - side * (WHEEL_W // 2)

    tire_main = s3d.material(s3d.cylinder(f"{tag}_tire", WHEEL_D, WHEEL_W - 24), *TIRE)
    tire_main = s3d.at(tire_main, x=x_inner + side * 12, y=wy, z=WHEEL_R, ry=ry)

    sh_in = s3d.material(s3d.cylinder(f"{tag}_shin", WHEEL_D - 44, 12), *TIRE)
    sh_in = s3d.at(sh_in, x=x_inner, y=wy, z=WHEEL_R, ry=ry)

    sh_out = s3d.material(s3d.cylinder(f"{tag}_shout", WHEEL_D - 44, 12), *TIRE)
    sh_out = s3d.at(sh_out, x=x_inner + side * (WHEEL_W - 12), y=wy, z=WHEEL_R, ry=ry)

    rim = s3d.material(s3d.cylinder(f"{tag}_steelie", 430, 14), *STEELIE)
    rim = s3d.at(rim, x=x_inner + side * (WHEEL_W - 10), y=wy, z=WHEEL_R, ry=ry)

    cap = s3d.material(s3d.cylinder(f"{tag}_hubcap", 176, 16), *CHROME)
    cap = s3d.at(cap, x=x_inner + side * (WHEEL_W + 4), y=wy, z=WHEEL_R, ry=ry)

    return s3d.group(tag, tire_main, sh_in, sh_out, rim, cap)


def build():
    s3d.facets(16)
    parts = []

    # 1. Station-lofted 3-box lower body (y = -2580 nose header .. +2580 rear panel)
    stations = [
        (-2580, _hull_section(1620, 1740, 1620, 230, 500, 730)),
        (-2220, _hull_section(1740, 1880, 1740, 195, 535, 800)),
        (-1480, _hull_section(1780, 1910, 1790, 180, 550, 860)),
        (-860,  _hull_section(1780, 1920, 1800, 180, 560, 890)),
        (1280,  _hull_section(1780, 1920, 1800, 180, 560, 890)),
        (1580,  _hull_section(1760, 1900, 1770, 190, 555, 880)),
        (2580,  _hull_section(1640, 1780, 1660, 250, 545, 835)),
    ]
    placed_secs = [s3d.at(sec, y=yv, z=0, rx=90) for yv, sec in stations]
    hull = s3d.material(s3d.loft("body_hull", *placed_secs), *BLACK_PAINT)

    # Cut 4 high-tucked polygonal wheel arches (top at z = 712 mm, 32 mm above z = 680 tire crown)
    arch_prof = s3d.poly([
        (-405, -240),
        (405, -240),
        (405, 65),
        (265, 372),
        (-265, 372),
        (-405, 65),
    ])
    cutters = []
    well_liners = []
    for tag, sx, wy in (
        ("fl", 1, AXLE_Y_FRONT),
        ("fr", -1, AXLE_Y_FRONT),
        ("rl", 1, AXLE_Y_REAR),
        ("rr", -1, AXLE_Y_REAR),
    ):
        cutter = s3d.extrude(f"arch_cut_{tag}", arch_prof, 380)
        cutter = s3d.at(cutter, x=sx * 640, y=wy, z=WHEEL_R, rx=90, rz=90 if sx > 0 else -90)
        cutters.append(cutter)

        # Dark inner wheelhouse backing plate at x = +-640..664 so wells read opaque dark
        liner_prof = s3d.poly([
            (-390, -140),
            (390, -140),
            (390, 58),
            (252, 355),
            (-252, 355),
            (-390, 58),
        ])
        liner = s3d.material(s3d.extrude(f"well_liner_{tag}", liner_prof, 24), *WELL_DARK)
        liner = s3d.at(liner, x=sx * 640, y=wy, z=WHEEL_R, rx=90, rz=90 if sx > 0 else -90)
        well_liners.append(liner)

    hull = s3d.cut(hull, *cutters)
    parts.append(hull)
    parts.append(s3d.group("wheel_wells", *well_liners))

    # Subtle hood power-dome / center cowl panel (classic Crown Vic raised center hood plane)
    hood_Sec1 = s3d.at(s3d.poly([(-420, 0), (420, 0), (380, 26), (-380, 26)]), y=-2500, z=726, rx=90)
    hood_Sec2 = s3d.at(s3d.poly([(-540, 0), (540, 0), (490, 32), (-490, 32)]), y=-900, z=878, rx=90)
    hood_bulge = s3d.material(s3d.loft("hood_bulge", hood_Sec1, hood_Sec2), *BLACK_PAINT)
    parts.append(hood_bulge)

    # 2. Tumblehome 6-window greenhouse (z = 890 .. 1440): cut real recessed windows into black shell
    side_cab_prof = s3d.poly([
        (-860, 0),
        (1260, 0),
        (760, 550),
        (-280, 550),
    ])
    side_cab = s3d.at(s3d.extrude("cab_side", side_cab_prof, 1800, both=True), z=890, rx=90, rz=90)

    front_cab_prof = s3d.poly([
        (-875, 0),
        (875, 0),
        (715, 550),
        (-715, 550),
    ])
    front_cab = s3d.at(s3d.extrude("cab_tumblehome", front_cab_prof, 2400, both=True), y=200, z=890, rx=90)
    cabin_shell = s3d.material(s3d.intersect(side_cab, front_cab), *BLACK_PAINT)

    # Cut 3 side window openings through X + front windshield & rear backlight openings through Y
    win_front_prof = s3d.poly([(-760, 42), (105, 42), (105, 492), (-235, 492)])
    win_rear_prof = s3d.poly([(165, 42), (735, 42), (645, 492), (165, 492)])
    win_opera_prof = s3d.poly([(795, 42), (1145, 42), (725, 475), (700, 492)])
    win_cut_f = s3d.at(s3d.extrude("wcut_f", win_front_prof, 1900, both=True), z=890, rx=90, rz=90)
    win_cut_r = s3d.at(s3d.extrude("wcut_r", win_rear_prof, 1900, both=True), z=890, rx=90, rz=90)
    win_cut_o = s3d.at(s3d.extrude("wcut_o", win_opera_prof, 1900, both=True), z=890, rx=90, rz=90)

    ws_open_prof = s3d.poly([(-755, 42), (755, 42), (625, 492), (-625, 492)])
    ws_cut = s3d.at(s3d.extrude("wcut_ws", ws_open_prof, 2400, both=True), y=200, z=890, rx=90)

    # Inner dark-tinted glass core inset 24 mm inside the black pillar cage (zero coplanar faces)
    core_side_prof = s3d.poly([
        (-832, 20),
        (1232, 20),
        (742, 515),
        (-262, 515),
    ])
    core_side = s3d.at(s3d.extrude("glass_core_side", core_side_prof, 1760, both=True), z=890, rx=90, rz=90)
    core_front_prof = s3d.poly([
        (-850, 20),
        (850, 20),
        (694, 515),
        (-694, 515),
    ])
    core_front = s3d.at(s3d.extrude("glass_core_front", core_front_prof, 2360, both=True), y=200, z=890, rx=90)
    glass_core = s3d.material(s3d.intersect(core_side, core_front), *GLASS)

    cabin_frame = s3d.cut(cabin_shell, win_cut_f, win_cut_r, win_cut_o, ws_cut)
    parts.append(cabin_frame)
    parts.append(glass_core)

    # 3. Side mirrors (reach exact X = +-990 mm -> 1980 mm total width), door handles & rub strips
    trim_parts = []
    for k, sx in enumerate((1, -1)):
        stalk = s3d.material(s3d.box(f"mirror_stalk_{k}", 60, 45, 36), *TRIM_DARK)
        stalk = s3d.at(stalk, x=sx * 865, y=-630, z=930)
        housing = s3d.material(s3d.box(f"mirror_head_{k}", 110, 95, 115), *BLACK_PAINT)
        housing = s3d.at(housing, x=sx * 935, y=-620, z=905)
        rub = s3d.material(s3d.box(f"door_molding_{k}", 22, 1860, 44), *TRIM_DARK)
        rub = s3d.at(rub, x=sx * 958, y=-20, z=455)
        rub_chr = s3d.material(s3d.box(f"door_chrome_{k}", 26, 1840, 12), *CHROME)
        rub_chr = s3d.at(rub_chr, x=sx * 960, y=-20, z=485)
        dh_f = s3d.material(s3d.box(f"handle_front_{k}", 20, 130, 32), *TRIM_DARK)
        dh_f = s3d.at(dh_f, x=sx * 912, y=-20, z=780)
        dh_r = s3d.material(s3d.box(f"handle_rear_{k}", 20, 130, 32), *TRIM_DARK)
        dh_r = s3d.at(dh_r, x=sx * 912, y=620, z=780)
        trim_parts.extend((stalk, housing, rub, rub_chr, dh_f, dh_r))

    # 4. Wraparound front & rear bumpers (exact Y = -2690 .. +2690 -> 5380 mm length)
    f_bmp_prof = s3d.poly([
        (-860, -2686),
        (860, -2686),
        (925, -2560),
        (925, -2120),
        (860, -2120),
        (860, -2520),
        (-860, -2520),
        (-860, -2120),
        (-925, -2120),
        (-925, -2560),
    ])
    f_bumper = s3d.material(s3d.at(s3d.extrude("front_bumper", f_bmp_prof, 185), z=235), *TRIM_DARK)

    r_bmp_prof = s3d.poly([
        (-865, 2690),
        (865, 2690),
        (925, 2550),
        (925, 1920),
        (860, 1920),
        (860, 2510),
        (-860, 2510),
        (-860, 1920),
        (-925, 1920),
        (-925, 2550),
    ])
    r_bumper = s3d.material(s3d.at(s3d.extrude("rear_bumper", r_bmp_prof, 195), z=250), *TRIM_DARK)
    trim_parts.extend((f_bumper, r_bumper))
    parts.append(s3d.group("bumpers_and_trim", *trim_parts))

    # 5. Front fascia: slatted chrome Crown Vic grille + rectangular headlamps + amber corner lenses
    fascia_parts = []
    grille_frame = s3d.material(s3d.box("grille_surround", 820, 36, 220), *CHROME)
    grille_frame = s3d.at(grille_frame, y=-2588, z=465)
    grille_void = s3d.material(s3d.box("grille_backing", 760, 24, 176), *WELL_DARK)
    grille_void = s3d.at(grille_void, y=-2602, z=487)
    fascia_parts.extend((grille_frame, grille_void))

    for s_idx, sz in enumerate((515, 555, 595, 635)):
        slat = s3d.material(s3d.box(f"grille_slat_{s_idx}", 748, 18, 14), *CHROME)
        slat = s3d.at(slat, y=-2612, z=sz)
        fascia_parts.append(slat)

    # Vertical center divider + hood ornament
    v_bar = s3d.material(s3d.box("grille_center_bar", 18, 20, 172), *CHROME)
    v_bar = s3d.at(v_bar, y=-2612, z=489)
    ornament = s3d.material(s3d.box("hood_ornament", 14, 34, 42), *CHROME)
    ornament = s3d.at(ornament, y=-2555, z=730)
    fascia_parts.extend((v_bar, ornament))

    for k, sx in enumerate((1, -1)):
        hl = s3d.material(s3d.box(f"headlamp_{k}", 250, 36, 138), *HEADLAMP)
        hl = s3d.at(hl, x=sx * 565, y=-2576, z=492)
        amber_c = s3d.material(s3d.box(f"corner_amber_{k}", 110, 85, 138), *AMBER)
        amber_c = s3d.at(amber_c, x=sx * 760, y=-2548, z=492)
        bmp_sig = s3d.material(s3d.box(f"bumper_amber_{k}", 190, 16, 38), *AMBER)
        bmp_sig = s3d.at(bmp_sig, x=sx * 590, y=-2682, z=315)
        tail = s3d.material(s3d.box(f"taillamp_{k}", 135, 65, 250), *TAILLAMP)
        tail = s3d.at(tail, x=sx * 755, y=2565, z=510)
        fascia_parts.extend((hl, amber_c, bmp_sig, tail))

    rear_chrome = s3d.material(s3d.box("rear_trunk_trim", 1320, 26, 36), *CHROME)
    rear_chrome = s3d.at(rear_chrome, y=2584, z=635)
    fascia_parts.append(rear_chrome)
    parts.append(s3d.group("lighting_and_grille", *fascia_parts))

    # 6. Four fleet steelie wheels tucked high at z = 340 mm
    for tag, sx, wy in (
        ("wheel_fl", 1, AXLE_Y_FRONT),
        ("wheel_fr", -1, AXLE_Y_FRONT),
        ("wheel_rl", 1, AXLE_Y_REAR),
        ("wheel_rr", -1, AXLE_Y_REAR),
    ):
        parts.append(_make_wheel_group(tag, sx, wy))

    return s3d.assembly("veh_crown_vic_98", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/veh_crown_vic_98.glb")
