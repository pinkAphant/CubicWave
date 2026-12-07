"""Kolmogorov 4-door boxy off-road SUV: 1920 x 4820 x 1820 mm.

Authored in sand3d mm Z-up with nose at -Y (-2410) and tail at +Y (+2410),
seated on tire contact at Z = 0. Matches suv4Door.ts proportions with lifted
beadlock tires, roof rack with crossbars, rear-mounted spare tire, skid plate,
and boxy 6-window greenhouse.
"""
import math
import sand3d as s3d

BODY_PAINT = ("painted_metal", "#1B5E3A")
TRIM_DARK = ("plastic", "#1E2228")
WELL_DARK = ("plastic", "#0E1013")
SKID_STEEL = ("steel", "#98A2AD")
BEADLOCK = ("aluminium", "#BCC4CE")
RIM_DARK = ("painted_metal", "#252930")
GLASS = ("glass", "#24384A")
HEADLAMP = ("light", "#EEF4FA")
AMBER = ("light", "#E88B1C")
TAILLAMP = ("light", "#C42222")
TIRE = ("rubber", "#1A1D21")

WHEEL_D = 790
WHEEL_R = WHEEL_D // 2
WHEEL_W = 275
AXLE_Y_FRONT = -1460
AXLE_Y_REAR = 1440
TRACK_X = 825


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

    tire_main = s3d.at(s3d.material(s3d.cylinder(f"{tag}_tire", WHEEL_D, WHEEL_W - 28), *TIRE), x=x_in + side * 14, y=wy, z=WHEEL_R, ry=ry)
    sh_in = s3d.at(s3d.material(s3d.cylinder(f"{tag}_shin", WHEEL_D - 52, 14), *TIRE), x=x_in, y=wy, z=WHEEL_R, ry=ry)
    sh_out = s3d.at(s3d.material(s3d.cylinder(f"{tag}_shout", WHEEL_D - 52, 14), *TIRE), x=x_in + side * (WHEEL_W - 14), y=wy, z=WHEEL_R, ry=ry)
    rim = s3d.at(s3d.material(s3d.cylinder(f"{tag}_rim", 455, 18), *RIM_DARK), x=x_in + side * (WHEEL_W - 14), y=wy, z=WHEEL_R, ry=ry)
    ring = s3d.at(s3d.material(s3d.cylinder(f"{tag}_beadring", 490, 10), *BEADLOCK), x=x_in + side * (WHEEL_W - 6), y=wy, z=WHEEL_R, ry=ry)
    hub = s3d.at(s3d.material(s3d.cylinder(f"{tag}_hub", 145, 22), *SKID_STEEL), x=x_in + side * (WHEEL_W + 2), y=wy, z=WHEEL_R, ry=ry)

    bolts = []
    for i in range(8):
        ang = math.radians(i * 45)
        by = wy + math.cos(ang) * 212
        bz = WHEEL_R + math.sin(ang) * 212
        b = s3d.at(s3d.material(s3d.cylinder(f"{tag}_bolt_{i}", 24, 14), *RIM_DARK),
                   x=x_in + side * (WHEEL_W - 2), y=by, z=bz, ry=ry)
        bolts.append(b)
    return s3d.group(tag, tire_main, sh_in, sh_out, rim, ring, hub, *bolts)


def build():
    s3d.facets(16)
    parts = []

    # 1. Tall boxy SUV lower hull (y = -2330 .. +2230)
    stations = [
        (-2330, _hull_section(1660, 1800, 1700, 395, 680, 930)),
        (-1960, _hull_section(1790, 1900, 1820, 355, 710, 1005)),
        (-1460, _hull_section(1830, 1920, 1860, 355, 725, 1035)),
        (-1120, _hull_section(1830, 1920, 1860, 355, 730, 1040)),
        (1440,  _hull_section(1830, 1920, 1860, 355, 730, 1040)),
        (2230,  _hull_section(1740, 1860, 1800, 385, 720, 1030)),
    ]
    hull = s3d.material(s3d.loft("suv_hull", *[s3d.at(s, y=yv, z=0, rx=90) for yv, s in stations]), *BODY_PAINT)

    # Cut large off-road wheel arches + dark liners
    arch_prof = s3d.poly([(-465, -260), (465, -260), (465, 75), (305, 435), (-305, 435), (-465, 75)])
    liner_prof = s3d.poly([(-450, -150), (450, -150), (450, 66), (290, 420), (-290, 420), (-450, 66)])
    cutters, liners = [], []
    for tag, sx, wy in (("fl", 1, AXLE_Y_FRONT), ("fr", -1, AXLE_Y_FRONT), ("rl", 1, AXLE_Y_REAR), ("rr", -1, AXLE_Y_REAR)):
        cutters.append(s3d.at(s3d.extrude(f"arch_cut_{tag}", arch_prof, 380), x=sx * 630, y=wy, z=WHEEL_R, rx=90, rz=90 if sx > 0 else -90))
        ln = s3d.material(s3d.extrude(f"well_liner_{tag}", liner_prof, 26), *WELL_DARK)
        liners.append(s3d.at(ln, x=sx * 630, y=wy, z=WHEEL_R, rx=90, rz=90 if sx > 0 else -90))
    hull = s3d.cut(hull, *cutters)
    parts.append(hull)
    parts.append(s3d.group("wheel_wells", *liners))

    # 2. Upright 6-window SUV greenhouse (z = 1040 .. 1760)
    side_cab = s3d.at(
        s3d.extrude("cab_side", s3d.poly([(-1120, 0), (2180, 0), (1990, 720), (-580, 720)]), 1860, both=True),
        z=1040, rx=90, rz=90,
    )
    front_cab = s3d.at(
        s3d.extrude("cab_front", s3d.poly([(-910, 0), (910, 0), (795, 720), (-795, 720)]), 3500, both=True),
        y=530, z=1040, rx=90,
    )
    cab_shell = s3d.material(s3d.intersect(side_cab, front_cab), *BODY_PAINT)

    wf_cut = s3d.at(s3d.extrude("wcut_f", s3d.poly([(-975, 45), (50, 45), (50, 645), (-520, 645)]), 1980, both=True), z=1040, rx=90, rz=90)
    wm_cut = s3d.at(s3d.extrude("wcut_m", s3d.poly([(135, 45), (1040, 45), (1040, 645), (135, 645)]), 1980, both=True), z=1040, rx=90, rz=90)
    wr_cut = s3d.at(s3d.extrude("wcut_r", s3d.poly([(1130, 45), (2025, 45), (1895, 645), (1130, 645)]), 1980, both=True), z=1040, rx=90, rz=90)
    ws_cut = s3d.at(s3d.extrude("wcut_ws", s3d.poly([(-790, 45), (790, 45), (695, 645), (-695, 645)]), 3500, both=True), y=530, z=1040, rx=90)
    cab_frame = s3d.cut(cab_shell, wf_cut, wm_cut, wr_cut, ws_cut)

    g_side = s3d.at(s3d.extrude("glass_side", s3d.poly([(-1090, 22), (2150, 22), (1966, 685), (-558, 685)]), 1820, both=True), z=1040, rx=90, rz=90)
    g_front = s3d.at(s3d.extrude("glass_front", s3d.poly([(-884, 22), (884, 22), (772, 685), (-772, 685)]), 3440, both=True), y=530, z=1040, rx=90)
    glass_core = s3d.material(s3d.intersect(g_side, g_front), *GLASS)
    parts.extend([cab_frame, glass_core])

    # 3. Roof rack rails + crossbars (reaches z = 1820 mm), rear-mounted spare tire, bumpers, skid plate
    trim = []
    for k, sx in enumerate((1, -1)):
        rail = s3d.material(s3d.at(s3d.box(f"roof_rail_{k}", 42, 2320, 42), x=sx * 675, y=680, z=1778), *TRIM_DARK)
        for p_idx, py in enumerate((-380, 680, 1740)):
            post = s3d.material(s3d.at(s3d.box(f"roof_post_{k}_{p_idx}", 42, 65, 36), x=sx * 675, y=py, z=1748), *TRIM_DARK)
            trim.append(post)
        trim.append(rail)
    for c_idx, cy in enumerate((-120, 680, 1480)):
        cbar = s3d.material(s3d.at(s3d.box(f"roof_crossbar_{c_idx}", 1340, 52, 26), y=cy, z=1792), *TRIM_DARK)
        trim.append(cbar)

    # Rear tailgate-mounted full-size spare tire (extends to y = +2410)
    sp_tire = s3d.material(s3d.at(s3d.cylinder("spare_tire", 740, 230), y=2180, z=1020, rx=-90), *TIRE)
    sp_rim = s3d.material(s3d.at(s3d.cylinder("spare_rim", 440, 30), y=2395, z=1020, rx=-90), *RIM_DARK)
    sp_cap = s3d.material(s3d.at(s3d.cylinder("spare_hub", 150, 25), y=2405, z=1020, rx=-90), *SKID_STEEL)
    trim.extend([sp_tire, sp_rim, sp_cap])

    # Heavy off-road bumpers + front skid plate + side running boards + mirrors
    f_bmp = s3d.material(s3d.at(s3d.box("front_bumper", 1840, 165, 200), y=-2328, z=370), *TRIM_DARK)
    skid = s3d.material(s3d.at(s3d.box("front_skid_plate", 1120, 180, 32), y=-2270, z=335, rx=28), *SKID_STEEL)
    r_bmp = s3d.material(s3d.at(s3d.box("rear_bumper", 1840, 155, 190), y=2245, z=380), *TRIM_DARK)
    trim.extend([f_bmp, skid, r_bmp])

    for k, sx in enumerate((1, -1)):
        board = s3d.material(s3d.at(s3d.box(f"running_board_{k}", 130, 1820, 38), x=sx * 910, y=-10, z=355), *TRIM_DARK)
        stalk = s3d.material(s3d.at(s3d.box(f"mirror_stalk_{k}", 60, 42, 34), x=sx * 895, y=-830, z=1080), *TRIM_DARK)
        head = s3d.material(s3d.at(s3d.box(f"mirror_head_{k}", 85, 76, 145), x=sx * 945, y=-820, z=1045), *TRIM_DARK)
        dh_f = s3d.material(s3d.at(s3d.box(f"handle_f_{k}", 20, 130, 32), x=sx * 930, y=-110, z=935), *TRIM_DARK)
        dh_r = s3d.material(s3d.at(s3d.box(f"handle_r_{k}", 20, 130, 32), x=sx * 930, y=820, z=935), *TRIM_DARK)
        trim.extend([board, stalk, head, dh_f, dh_r])
    parts.append(s3d.group("bumpers_and_trim", *trim))

    # 4. 7-slot off-road grille, round headlamps, vertical rear lamps
    fascia = []
    g_box = s3d.material(s3d.at(s3d.box("grille_backing", 960, 32, 240), y=-2342, z=665), *WELL_DARK)
    fascia.append(g_box)
    for i in range(6):
        gx = -375 + i * 150
        bar = s3d.material(s3d.at(s3d.box(f"grille_vbar_{i}", 26, 22, 225), x=gx, y=-2352, z=672), *BODY_PAINT)
        fascia.append(bar)

    for k, sx in enumerate((1, -1)):
        hl = s3d.material(s3d.at(s3d.cylinder(f"headlamp_{k}", 195, 36), x=sx * 645, y=-2330, z=775, rx=90), *HEADLAMP)
        amb = s3d.material(s3d.at(s3d.box(f"turn_amber_{k}", 165, 34, 58), x=sx * 645, y=-2338, z=625), *AMBER)
        tl = s3d.material(s3d.at(s3d.box(f"taillamp_{k}", 135, 52, 290), x=sx * 820, y=2228, z=700), *TAILLAMP)
        fascia.extend([hl, amb, tl])
    parts.append(s3d.group("lighting_and_grille", *fascia))

    # 5. Four beadlock off-road wheels
    for tag, sx, wy in (("wheel_fl", 1, AXLE_Y_FRONT), ("wheel_fr", -1, AXLE_Y_FRONT), ("wheel_rl", 1, AXLE_Y_REAR), ("wheel_rr", -1, AXLE_Y_REAR)):
        parts.append(_make_wheel(tag, sx, wy))

    return s3d.assembly("garage_suv", *parts)


if __name__ == "__main__":
    s3d.export(build(), "garage_suv.glb")
