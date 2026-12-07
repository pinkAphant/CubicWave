"""Rust post-apocalyptic armored scrap truck: 2140 x 5180 x 1980 mm.

Authored in sand3d mm Z-up with nose at -Y (-2590) and tail at +Y (+2590),
seated on tire contact at Z = 0. Salvaged off-road war-rig with bolted oxidized
steel armor plates, slatted armored windshield visor, spiked front ram plow,
twin vertical exhaust stacks, rear flatbed gun-shield walls, fuel drum, and
oversized knobby off-road tires.
"""
import math
import sand3d as s3d

RUST_IRON = ("painted_metal", "#7A3E24")
SCRAP_STEEL = ("steel", "#454B52")
DARK_IRON = ("steel", "#262A2F")
WELL_DARK = ("plastic", "#0E1013")
HAZARD_YEL = ("painted_metal", "#C89820")
DRUM_RED = ("painted_metal", "#9C261E")
GLASS = ("glass", "#243036")
HEADLAMP = ("light", "#F5D98C")
TAILLAMP = ("light", "#B8221C")
TIRE = ("rubber", "#181A1D")

WHEEL_D = 920
WHEEL_R = WHEEL_D // 2
WHEEL_W = 320
AXLE_Y_FRONT = -1480
AXLE_Y_REAR = 1420
TRACK_X = 890


def _hull_section(w_bot: int, w_waist: int, w_top: int, z_bot: int, z_waist: int, z_top: int):
    hb, hw, ht = w_bot // 2, w_waist // 2, w_top // 2
    return s3d.poly([
        (-hb, z_bot), (hb, z_bot), (hw, z_waist),
        (ht, z_top), (-ht, z_top), (-hw, z_waist),
    ])


def _make_knobby_wheel(tag: str, side: int, wy: int):
    cx = side * TRACK_X
    ry = 90 if side > 0 else -90
    x_in = cx - side * (WHEEL_W // 2)

    tire_main = s3d.at(s3d.material(s3d.cylinder(f"{tag}_tire", WHEEL_D, WHEEL_W - 28), *TIRE), x=x_in + side * 14, y=wy, z=WHEEL_R, ry=ry)
    sh_in = s3d.at(s3d.material(s3d.cylinder(f"{tag}_shin", WHEEL_D - 56, 14), *TIRE), x=x_in, y=wy, z=WHEEL_R, ry=ry)
    sh_out = s3d.at(s3d.material(s3d.cylinder(f"{tag}_shout", WHEEL_D - 56, 14), *TIRE), x=x_in + side * (WHEEL_W - 14), y=wy, z=WHEEL_R, ry=ry)
    rim = s3d.at(s3d.material(s3d.cylinder(f"{tag}_rim", 470, 24), *RUST_IRON), x=x_in + side * (WHEEL_W - 18), y=wy, z=WHEEL_R, ry=ry)
    ring = s3d.at(s3d.material(s3d.cylinder(f"{tag}_ring", 510, 12), *SCRAP_STEEL), x=x_in + side * (WHEEL_W - 8), y=wy, z=WHEEL_R, ry=ry)
    hub = s3d.at(s3d.material(s3d.cylinder(f"{tag}_hub", 165, 28), *DARK_IRON), x=x_in + side * (WHEEL_W + 4), y=wy, z=WHEEL_R, ry=ry)

    # Lug studs around rim
    lugs = []
    for i in range(6):
        ang = math.radians(i * 60)
        ly = wy + math.cos(ang) * 145
        lz = WHEEL_R + math.sin(ang) * 145
        lug = s3d.at(s3d.material(s3d.cylinder(f"{tag}_lug_{i}", 34, 18), *SCRAP_STEEL),
                     x=x_in + side * (WHEEL_W - 2), y=ly, z=lz, ry=ry)
        lugs.append(lug)
    return s3d.group(tag, tire_main, sh_in, sh_out, rim, ring, hub, *lugs)


def build():
    s3d.facets(16)
    parts = []

    # 1. Heavy lifted scrap-truck lower hull (y = -2320 .. +2480)
    stations = [
        (-2320, _hull_section(1720, 1880, 1780, 480, 780, 1060)),
        (-1920, _hull_section(1840, 1980, 1880, 450, 810, 1120)),
        (-1480, _hull_section(1880, 2020, 1920, 450, 825, 1150)),
        (-960,  _hull_section(1880, 2020, 1920, 450, 830, 1160)),
        (580,   _hull_section(1880, 2020, 1920, 450, 830, 1160)),
        (1420,  _hull_section(1880, 2020, 1920, 450, 830, 1160)),
        (2480,  _hull_section(1820, 1960, 1880, 480, 825, 1150)),
    ]
    hull = s3d.material(s3d.loft("scrap_hull", *[s3d.at(s, y=yv, z=0, rx=90) for yv, s in stations]), *RUST_IRON)

    # Cut open rear combat flatbed tub (y = 660 .. 2390)
    bed_cut = s3d.at(s3d.box("bed_void", 1680, 1730, 620), y=1525, z=620)
    hull = s3d.cut(hull, bed_cut)

    # Cut oversized wheel arches + liners
    arch_prof = s3d.poly([(-540, -280), (540, -280), (540, 95), (350, 505), (-350, 505), (-540, 95)])
    liner_prof = s3d.poly([(-520, -160), (520, -160), (520, 85), (335, 490), (-335, 490), (-520, 85)])
    cutters, liners = [], []
    for tag, sx, wy in (("fl", 1, AXLE_Y_FRONT), ("fr", -1, AXLE_Y_FRONT), ("rl", 1, AXLE_Y_REAR), ("rr", -1, AXLE_Y_REAR)):
        cutters.append(s3d.at(s3d.extrude(f"arch_cut_{tag}", arch_prof, 420), x=sx * 645, y=wy, z=WHEEL_R, rx=90, rz=90 if sx > 0 else -90))
        ln = s3d.material(s3d.extrude(f"well_liner_{tag}", liner_prof, 26), *WELL_DARK)
        liners.append(s3d.at(ln, x=sx * 645, y=wy, z=WHEEL_R, rx=90, rz=90 if sx > 0 else -90))
    hull = s3d.cut(hull, *cutters)
    parts.append(hull)
    parts.append(s3d.group("wheel_wells", *liners))

    # 2. Armored truck cab (y = -960 .. +580, z = 1160 .. 1820) with slatted windshield visor
    side_cab = s3d.at(
        s3d.extrude("cab_side", s3d.poly([(-960, 0), (580, 0), (490, 660), (-560, 660)]), 1920, both=True),
        z=1160, rx=90, rz=90,
    )
    front_cab = s3d.at(
        s3d.extrude("cab_front", s3d.poly([(-940, 0), (940, 0), (820, 660), (-820, 660)]), 1800, both=True),
        y=-190, z=1160, rx=90,
    )
    cab_shell = s3d.material(s3d.intersect(side_cab, front_cab), *SCRAP_STEEL)

    wf_cut = s3d.at(s3d.extrude("wcut_f", s3d.poly([(-800, 65), (380, 65), (340, 560), (-490, 560)]), 2040, both=True), z=1160, rx=90, rz=90)
    ws_cut = s3d.at(s3d.extrude("wcut_ws", s3d.poly([(-790, 65), (790, 65), (695, 560), (-695, 560)]), 1800, both=True), y=-190, z=1160, rx=90)
    cab_frame = s3d.cut(cab_shell, wf_cut, ws_cut)

    g_side = s3d.at(s3d.extrude("glass_side", s3d.poly([(-928, 30), (548, 30), (464, 622), (-534, 622)]), 1870, both=True), z=1160, rx=90, rz=90)
    g_front = s3d.at(s3d.extrude("glass_front", s3d.poly([(-910, 30), (910, 30), (794, 622), (-794, 622)]), 1740, both=True), y=-190, z=1160, rx=90)
    glass_core = s3d.material(s3d.intersect(g_side, g_front), *GLASS)
    parts.extend([cab_frame, glass_core])

    # 3. Welded scrap armor: slatted windshield visor, side armor plates, spiked front ram plow, exhaust stacks
    armor = []
    # Windshield armor slats
    for s_idx, (sy, sz) in enumerate(((-880, 1270), (-790, 1415), (-700, 1560), (-615, 1700))):
        slat = s3d.material(s3d.at(s3d.box(f"ws_armor_slat_{s_idx}", 1680, 42, 62), y=sy, z=sz, rx=-28), *DARK_IRON)
        armor.append(slat)

    # Spiked front ram plow (extends to y = -2590)
    plow_main = s3d.material(s3d.at(s3d.box("ram_plow_blade", 2060, 120, 420), y=-2485, z=360, rx=-22), *DARK_IRON)
    plow_stripe = s3d.material(s3d.at(s3d.box("ram_plow_hazard", 1960, 40, 75), y=-2555, z=440, rx=-22), *HAZARD_YEL)
    armor.extend([plow_main, plow_stripe])
    for sp_idx, sx in enumerate((-780, -390, 0, 390, 780)):
        spike = s3d.material(s3d.at(s3d.cone(f"ram_spike_{sp_idx}", 92, 16, 210), x=sx, y=-2380, z=480, rx=90), *SCRAP_STEEL)
        armor.append(spike)

    # Side bolted armor plates + window bars + twin vertical exhaust stacks (z = 1980 mm)
    for k, sx in enumerate((1, -1)):
        plate = s3d.material(s3d.at(s3d.box(f"door_armor_{k}", 42, 1420, 560), x=sx * 1020, y=-180, z=560), *SCRAP_STEEL)
        f_guard = s3d.material(s3d.at(s3d.box(f"fender_armor_{k}", 56, 1180, 140), x=sx * 1035, y=1540, z=1060), *DARK_IRON)
        stack = s3d.material(s3d.at(s3d.cylinder(f"exhaust_stack_{k}", 110, 1260), x=sx * 950, y=645, z=720), *DARK_IRON)
        stack_tip = s3d.material(s3d.at(s3d.cylinder(f"exhaust_tip_{k}", 122, 65), x=sx * 950, y=645, z=1915), *RUST_IRON)
        # Side cab window bars
        for b_idx, bz in enumerate((1320, 1470, 1620)):
            wbar = s3d.material(s3d.at(s3d.box(f"side_bar_{k}_{b_idx}", 24, 1120, 26), x=sx * 920, y=-180, z=bz), *DARK_IRON)
            armor.append(wbar)
        armor.extend([plate, f_guard, stack, stack_tip])

    # Rear flatbed combat armor walls + strapped red fuel drum + ammo crate
    bed_floor = s3d.material(s3d.at(s3d.box("bed_steel_floor", 1660, 1710, 32), y=1525, z=610), *DARK_IRON)
    for k, sx in enumerate((1, -1)):
        shield = s3d.material(s3d.at(s3d.box(f"bed_armor_wall_{k}", 46, 1640, 440), x=sx * 870, y=1560, z=1140), *SCRAP_STEEL)
        armor.append(shield)
    drum = s3d.material(s3d.at(s3d.cylinder("bed_fuel_drum", 580, 880), x=-390, y=1180, z=640), *DRUM_RED)
    crate = s3d.material(s3d.at(s3d.box("bed_ammo_crate", 620, 740, 440), x=380, y=1480, z=640), *HAZARD_YEL)
    r_bmp = s3d.material(s3d.at(s3d.box("rear_iron_bumper", 1940, 165, 210), y=2505, z=480), *DARK_IRON)
    armor.extend([bed_floor, drum, crate, r_bmp])
    parts.append(s3d.group("scrap_armor_and_cargo", *armor))

    # 4. Caged headlamps, radiator grille mesh, rear iron-caged taillights
    fascia = []
    rad = s3d.material(s3d.at(s3d.box("radiator_mesh", 980, 38, 320), y=-2335, z=740), *WELL_DARK)
    fascia.append(rad)
    for i in range(5):
        bar = s3d.material(s3d.at(s3d.box(f"grille_rebar_{i}", 960, 22, 20), y=-2352, z=770 + i * 62), *SCRAP_STEEL)
        fascia.append(bar)
    for k, sx in enumerate((1, -1)):
        hl = s3d.material(s3d.at(s3d.cylinder(f"headlamp_{k}", 195, 42), x=sx * 675, y=-2325, z=875, rx=90), *HEADLAMP)
        tl = s3d.material(s3d.at(s3d.box(f"taillamp_{k}", 155, 48, 220), x=sx * 795, y=2482, z=780), *TAILLAMP)
        fascia.extend([hl, tl])
    parts.append(s3d.group("lighting_and_grille", *fascia))

    # 5. Four oversized knobby off-road wheels
    for tag, sx, wy in (("wheel_fl", 1, AXLE_Y_FRONT), ("wheel_fr", -1, AXLE_Y_FRONT), ("wheel_rl", 1, AXLE_Y_REAR), ("wheel_rr", -1, AXLE_Y_REAR)):
        parts.append(_make_knobby_wheel(tag, sx, wy))

    return s3d.assembly("mashup_rust_armored_scrap_truck", *parts)


if __name__ == "__main__":
    s3d.export(build(), "mashup_rust_armored_scrap_truck.glb")
