"""80s Vice City exotic sports wedge supercar: 2040 x 4420 x 1140 mm.

Authored in sand3d mm Z-up with nose at -Y (-2210) and tail at +Y (+2210),
seated on tire contact at Z = 0. Iconic 1980s razor-wedge silhouette in Miami
coral-magenta with cheese-grater side air strakes, pop-up headlamp pods, louvered
rear engine deck, tall pedestal rear wing, quad exhaust, and deep-dish turbofans.
"""
import math
import sand3d as s3d

BODY_PAINT = ("painted_metal", "#E0467A")
TRIM_DARK = ("plastic", "#191C22")
WELL_DARK = ("plastic", "#0D0F12")
GOLD_RIM = ("brass", "#D4AE4A")
CHROME = ("chrome", "#D8DEE6")
GLASS = ("glass", "#1E2D3D")
HEADLAMP = ("light", "#F4F8FF")
AMBER = ("light", "#F29822")
TAILLAMP = ("light", "#E02424")
TIRE = ("rubber", "#181B1F")

WHEEL_D = 640
WHEEL_R = WHEEL_D // 2
WHEEL_W_F = 240
WHEEL_W_R = 310
AXLE_Y_FRONT = -1320
AXLE_Y_REAR = 1220
TRACK_X_F = 860
TRACK_X_R = 875


def _hull_section(w_bot: int, w_waist: int, w_top: int, z_bot: int, z_waist: int, z_top: int):
    hb, hw, ht = w_bot // 2, w_waist // 2, w_top // 2
    return s3d.poly([
        (-hb, z_bot), (hb, z_bot), (hw, z_waist),
        (ht, z_top), (-ht, z_top), (-hw, z_waist),
    ])


def _make_turbofan_wheel(tag: str, side: int, wy: int, w_w: int, track_x: int):
    cx = side * track_x
    ry = 90 if side > 0 else -90
    x_in = cx - side * (w_w // 2)

    tire_main = s3d.at(s3d.material(s3d.cylinder(f"{tag}_tire", WHEEL_D, w_w - 24), *TIRE), x=x_in + side * 12, y=wy, z=WHEEL_R, ry=ry)
    sh_in = s3d.at(s3d.material(s3d.cylinder(f"{tag}_shin", WHEEL_D - 40, 12), *TIRE), x=x_in, y=wy, z=WHEEL_R, ry=ry)
    sh_out = s3d.at(s3d.material(s3d.cylinder(f"{tag}_shout", WHEEL_D - 40, 12), *TIRE), x=x_in + side * (w_w - 12), y=wy, z=WHEEL_R, ry=ry)
    barrel = s3d.at(s3d.material(s3d.cylinder(f"{tag}_barrel", 430, 32), *CHROME), x=x_in + side * (w_w - 30), y=wy, z=WHEEL_R, ry=ry)
    dish = s3d.at(s3d.material(s3d.cylinder(f"{tag}_dish", 385, 16), *GOLD_RIM), x=x_in + side * (w_w - 18), y=wy, z=WHEEL_R, ry=ry)
    nut = s3d.at(s3d.material(s3d.cylinder(f"{tag}_centerlock", 96, 22), *CHROME), x=x_in + side * (w_w - 6), y=wy, z=WHEEL_R, ry=ry)

    fins = []
    for i in range(5):
        ang = math.radians(i * 72)
        sy = wy + math.cos(ang) * 118
        sz = WHEEL_R + math.sin(ang) * 118
        fin = s3d.at(s3d.material(s3d.cylinder(f"{tag}_hole_{i}", 72, 12), *WELL_DARK),
                     x=x_in + side * (w_w - 8), y=sy, z=sz, ry=ry)
        fins.append(fin)
    return s3d.group(tag, tire_main, sh_in, sh_out, barrel, dish, nut, *fins)


def build():
    s3d.facets(16)
    parts = []

    # 1. Razor-wedge mid-engine lower hull (y = -2190 .. +2190)
    stations = [
        (-2190, _hull_section(1680, 1800, 1700, 165, 310, 440)),
        (-1760, _hull_section(1840, 1950, 1860, 150, 390, 610)),
        (-1320, _hull_section(1890, 1990, 1900, 150, 445, 735)),
        (-620,  _hull_section(1910, 2020, 1920, 150, 490, 775)),
        (640,   _hull_section(1940, 2040, 1950, 155, 520, 815)),
        (1220,  _hull_section(1940, 2040, 1960, 165, 535, 835)),
        (2190,  _hull_section(1840, 1980, 1890, 215, 540, 825)),
    ]
    hull = s3d.material(s3d.loft("wedge_hull", *[s3d.at(s, y=yv, z=0, rx=90) for yv, s in stations]), *BODY_PAINT)

    # Cut wheel wells + liners
    arch_prof = s3d.poly([(-375, -230), (375, -230), (375, 55), (242, 355), (-242, 355), (-375, 55)])
    liner_prof = s3d.poly([(-362, -135), (362, -135), (362, 48), (230, 340), (-230, 340), (-362, 48)])
    cutters, liners = [], []
    for tag, sx, wy, ix in (("fl", 1, AXLE_Y_FRONT, 680), ("fr", -1, AXLE_Y_FRONT, 680), ("rl", 1, AXLE_Y_REAR, 650), ("rr", -1, AXLE_Y_REAR, 650)):
        cutters.append(s3d.at(s3d.extrude(f"arch_cut_{tag}", arch_prof, 410), x=sx * ix, y=wy, z=WHEEL_R, rx=90, rz=90 if sx > 0 else -90))
        ln = s3d.material(s3d.extrude(f"well_liner_{tag}", liner_prof, 24), *WELL_DARK)
        liners.append(s3d.at(ln, x=sx * ix, y=wy, z=WHEEL_R, rx=90, rz=90 if sx > 0 else -90))
    hull = s3d.cut(hull, *cutters)
    parts.append(hull)
    parts.append(s3d.group("wheel_wells", *liners))

    # 2. Ultra-low forward-cab wedge greenhouse (z = 760 .. 1105)
    side_cab = s3d.at(
        s3d.extrude("cab_side", s3d.poly([(-1180, 0), (880, 0), (340, 345), (-280, 345)]), 1800, both=True),
        z=760, rx=90, rz=90,
    )
    front_cab = s3d.at(
        s3d.extrude("cab_front", s3d.poly([(-870, 0), (870, 0), (630, 345), (-630, 345)]), 2200, both=True),
        y=-150, z=760, rx=90,
    )
    cab_shell = s3d.material(s3d.intersect(side_cab, front_cab), *BODY_PAINT)

    wf_cut = s3d.at(s3d.extrude("wcut_f", s3d.poly([(-965, 28), (420, 28), (245, 300), (-240, 300)]), 1920, both=True), z=760, rx=90, rz=90)
    ws_cut = s3d.at(s3d.extrude("wcut_ws", s3d.poly([(-760, 28), (760, 28), (545, 300), (-545, 300)]), 2200, both=True), y=-150, z=760, rx=90)
    cab_frame = s3d.cut(cab_shell, wf_cut, ws_cut)

    g_side = s3d.at(s3d.extrude("glass_side", s3d.poly([(-1145, 14), (845, 14), (322, 322), (-262, 322)]), 1760, both=True), z=760, rx=90, rz=90)
    g_front = s3d.at(s3d.extrude("glass_front", s3d.poly([(-844, 14), (844, 14), (608, 322), (-608, 322)]), 2140, both=True), y=-150, z=760, rx=90)
    glass_core = s3d.material(s3d.intersect(g_side, g_front), *GLASS)
    parts.extend([cab_frame, glass_core])

    # 3. 80s side strakes, louvered engine deck, tall pedestal rear wing (z = 1140), front splitter, quad exhaust
    aero = []
    # Side intake pockets & 4 horizontal Testarossa strakes per side
    for k, sx in enumerate((1, -1)):
        pocket = s3d.material(s3d.at(s3d.box(f"side_intake_{k}", 48, 1280, 310), x=sx * 995, y=140, z=360), *WELL_DARK)
        aero.append(pocket)
        for s_idx, sz in enumerate((400, 475, 550, 625)):
            strake = s3d.material(s3d.at(s3d.box(f"side_strake_{k}_{s_idx}", 56, 1340, 22), x=sx * 1005, y=140, z=sz), *BODY_PAINT)
            aero.append(strake)
        # Side mirrors
        stalk = s3d.material(s3d.at(s3d.box(f"mirror_stalk_{k}", 46, 36, 28), x=sx * 840, y=-620, z=790), *TRIM_DARK)
        head = s3d.material(s3d.at(s3d.box(f"mirror_head_{k}", 105, 86, 62), x=sx * 905, y=-605, z=780), *BODY_PAINT)
        aero.extend([stalk, head])

    # Louvered rear engine deck slats
    for l_idx, ly in enumerate((980, 1140, 1300, 1460, 1620, 1780)):
        louver = s3d.material(s3d.at(s3d.box(f"engine_louver_{l_idx}", 1180, 95, 22), y=ly, z=832, rx=-14), *TRIM_DARK)
        aero.append(louver)

    # Tall pedestal Countach-style rear wing (z = 830 .. 1140)
    wing_blade = s3d.material(s3d.at(s3d.box("rear_wing_blade", 1920, 240, 36), y=2040, z=1104, rx=6), *BODY_PAINT)
    aero.append(wing_blade)
    for k, sx in enumerate((1, -1)):
        strut = s3d.material(s3d.at(s3d.box(f"wing_strut_{k}", 42, 220, 285), x=sx * 540, y=2020, z=825), *BODY_PAINT)
        endplate = s3d.material(s3d.at(s3d.box(f"wing_endplate_{k}", 28, 280, 120), x=sx * 965, y=2040, z=1025), *BODY_PAINT)
        aero.extend([strut, endplate])

    # Front chin splitter & rear diffuser + quad chrome exhaust pipes
    splitter = s3d.material(s3d.at(s3d.box("front_splitter", 1840, 160, 36), y=-2130, z=145), *TRIM_DARK)
    diffuser = s3d.material(s3d.at(s3d.box("rear_diffuser", 1780, 120, 145), y=2148, z=205), *TRIM_DARK)
    aero.extend([splitter, diffuser])
    for e_idx, ex in enumerate((-560, -455, 455, 560)):
        exh = s3d.material(s3d.at(s3d.cylinder(f"quad_exhaust_{e_idx}", 72, 165), x=ex, y=2090, z=245, rx=90), *CHROME)
        aero.append(exh)
    parts.append(s3d.group("aero_and_trim", *aero))

    # 4. Pop-up headlamp pods (half-popped 80s vibe), front intake, louvered full-width taillights
    fascia = []
    f_intake = s3d.material(s3d.at(s3d.box("front_intake", 1220, 42, 115), y=-2198, z=205), *WELL_DARK)
    fascia.append(f_intake)
    for k, sx in enumerate((1, -1)):
        pod = s3d.material(s3d.at(s3d.box(f"popup_pod_{k}", 280, 220, 95), x=sx * 590, y=-1840, z=565, rx=-10), *BODY_PAINT)
        hl = s3d.material(s3d.at(s3d.box(f"popup_lamp_{k}", 245, 24, 72), x=sx * 590, y=-1954, z=575), *HEADLAMP)
        amb = s3d.material(s3d.at(s3d.box(f"front_amber_{k}", 195, 28, 52), x=sx * 640, y=-2188, z=325), *AMBER)
        tl = s3d.material(s3d.at(s3d.box(f"taillamp_{k}", 520, 38, 125), x=sx * 600, y=2190, z=640), *TAILLAMP)
        fascia.extend([pod, hl, amb, tl])

    rear_grille = s3d.material(s3d.at(s3d.box("rear_grille", 1820, 26, 155), y=2198, z=625), *WELL_DARK)
    fascia.append(rear_grille)
    for g_idx, gz in enumerate((650, 695, 740)):
        rslat = s3d.material(s3d.at(s3d.box(f"rear_slat_{g_idx}", 1800, 18, 14), y=2208, z=gz), *TRIM_DARK)
        fascia.append(rslat)
    parts.append(s3d.group("lighting_and_fascia", *fascia))

    # 5. Staggered wide deep-dish turbofan wheels
    parts.append(_make_turbofan_wheel("wheel_fl", 1, AXLE_Y_FRONT, WHEEL_W_F, TRACK_X_F))
    parts.append(_make_turbofan_wheel("wheel_fr", -1, AXLE_Y_FRONT, WHEEL_W_F, TRACK_X_F))
    parts.append(_make_turbofan_wheel("wheel_rl", 1, AXLE_Y_REAR, WHEEL_W_R, TRACK_X_R))
    parts.append(_make_turbofan_wheel("wheel_rr", -1, AXLE_Y_REAR, WHEEL_W_R, TRACK_X_R))

    return s3d.assembly("mashup_vice_sports_wedge", *parts)


if __name__ == "__main__":
    s3d.export(build(), "mashup_vice_sports_wedge.glb")
