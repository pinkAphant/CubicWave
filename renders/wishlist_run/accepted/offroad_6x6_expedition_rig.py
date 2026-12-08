"""Six-wheel overland expedition camper truck with insulated habitat box."""
import sand3d as s3d

OLIVE = ("painted_metal", "#525A4E")
CREAM = ("painted_metal", "#D8D4C4")
RUBBER = ("rubber", "#1E2024")
STEEL = ("steel", "#2A2E34")
SOLAR = ("glass", "#1C2E4A")
LIGHT = ("light", "#F2E8B8")

WHEEL_D = 860
WHEEL_W = 320


def _wheel(name, x, y, z):
    with s3d.facets(14):
        tire = s3d.at(s3d.material(s3d.cylinder(f"{name}_tire", WHEEL_D, WHEEL_W), *RUBBER), ry=90, x=x - WHEEL_W // 2, y=y, z=z + WHEEL_D // 2)
    return tire


def build():
    parts = []
    # Six-wheel chassis rails (z=220..340)
    for sx in (-620, 620):
        rail = s3d.at(s3d.material(s3d.box(f"chassis_rail_{sx}", 90, 6600, 120), *STEEL), x=sx, y=0, z=220)
        parts.append(rail)

    # Six 14-facet rubber tires seated at z=0
    for i, wy in enumerate((-2200, 0, 2200)):
        for sx in (-1, 1):
            wx = sx * (1220 - WHEEL_W // 2)
            parts.append(_wheel(f"wheel_{i}_{'l' if sx < 0 else 'r'}", wx, wy, 0))

    # Front cab-over hood & grille (y=-3400..-1400)
    hood = s3d.at(s3d.material(s3d.box("front_hood", 2080, 1900, 960), *OLIVE), y=-2450, z=340)
    bumper = s3d.at(s3d.material(s3d.box("front_bumper", 2200, 220, 240), *STEEL), y=-3380, z=260)
    grille = s3d.at(s3d.material(s3d.box("front_grille", 1240, 60, 480), *STEEL), y=-3410, z=520)
    parts.extend([hood, bumper, grille])

    # Front headlamps
    for sx in (-1, 1):
        hl = s3d.at(s3d.material(s3d.box(f"headlamp_{sx}", 260, 80, 200), *LIGHT), x=sx * 820, y=-3410, z=620)
        parts.append(hl)

    # Cab windshield & side windows
    ws = s3d.at(s3d.material(s3d.box("cab_windshield", 1840, 60, 620), *SOLAR), y=-1520, z=1300)
    parts.append(ws)
    for sx in (-1, 1):
        side_win = s3d.at(s3d.material(s3d.box(f"cab_side_win_{sx}", 40, 760, 520), *SOLAR), x=sx * 1020, y=-1900, z=1340)
        parts.append(side_win)

    # Insulated cream habitat box (y=-1400..+3200, z=340..2900)
    hab_floor = s3d.at(s3d.material(s3d.box("habitat_floor", 2240, 4600, 120), *CREAM), y=900, z=340)
    hab_roof = s3d.at(s3d.material(s3d.box("habitat_roof", 2240, 4600, 120), *CREAM), y=900, z=2780)
    hab_back = s3d.at(s3d.material(s3d.box("habitat_back", 2240, 120, 2320), *CREAM), y=3140, z=460)
    parts.extend([hab_floor, hab_roof, hab_back])

    for sx in (-1, 1):
        side_wall = s3d.at(s3d.material(s3d.box(f"habitat_side_{sx}", 100, 4480, 2320), *CREAM), x=sx * 1070, y=900, z=460)
        parts.append(side_wall)

    # Roof solar array (top at z=2900)
    solar = s3d.at(s3d.material(s3d.box("roof_solar_array", 1840, 2800, 40), *SOLAR), y=900, z=2900)
    parts.append(solar)

    # Rear spare wheel crane arm + spare tire
    crane = s3d.at(s3d.material(s3d.box("spare_crane_arm", 120, 120, 1100), *STEEL), x=860, y=3260, z=220)
    parts.append(crane)
    parts.append(_wheel("spare_wheel", 620, 3260, 1320))

    return s3d.assembly("offroad_6x6_expedition_rig", *parts)
