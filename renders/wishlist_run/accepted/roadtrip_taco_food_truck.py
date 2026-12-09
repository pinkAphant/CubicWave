"""Street-food taco truck with fold-out serving awning and menu sign."""
import sand3d as s3d

ORANGE = ("painted_metal", "#E89824")
TEAL = ("painted_metal", "#2A8468")
STEEL = ("brushed_steel", "#C4CCD2")
TIRE = ("rubber", "#1E2024")
SIGN_LIGHT = ("light", "#FFE88A")
GLASS = ("glass", "#9ED0EC")

WIDTH = 2220
LENGTH = 5840
HEIGHT = 2640


def build():
    parts = []
    # Wheels seated at z=0
    with s3d.facets(14):
        for sx in (-1020, 1020):
            for wy in (-1750, 1750):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"wheel_{sx}_{wy}", 620, 180), *TIRE), x=sx, y=wy, z=310, ry=90))

    # Box truck body (2040 wide)
    chassis = s3d.at(s3d.material(s3d.box("truck_chassis", 2040, LENGTH, 180), *ORANGE), z=220)
    cab_lower = s3d.at(s3d.material(s3d.box("cab_lower", 2040, 1320, 920), *ORANGE), y=-2260, z=400)
    cab_upper = s3d.at(s3d.material(s3d.box("cab_upper", 1960, 1180, 760), *ORANGE), y=-2220, z=1320)
    windshield = s3d.at(s3d.material(s3d.box("windshield", 1780, 40, 560), *GLASS), y=-2800, z=1380)
    cargo_box = s3d.at(s3d.material(s3d.box("cargo_box", 2040, 3960, 1620), *ORANGE), y=920, z=400)
    parts.extend([chassis, cab_lower, cab_upper, windshield, cargo_box])

    # Roof AC unit (top at z=2640)
    ac_unit = s3d.at(s3d.material(s3d.box("roof_ac_unit", 760, 760, 220), *STEEL), y=1200, z=2020)
    parts.append(ac_unit)

    # Fold-out serving awning on -X side (reaches x=-2220 -> total width 2220)
    awning = s3d.at(s3d.material(s3d.box("serving_awning", 180, 2400, 60), *TEAL), x=-1110, y=920, z=1620)
    awning_grp = s3d.group("awning_hinge_group", awning)
    parts.append(s3d.joint("awning_hinge", awning_grp, on=s3d.bbox(cargo_box, "-X+Z"), kind="revolute", axis="Y", range=(0, 75)))

    # Stainless counter shelf on -X side (reaches x=-1220 -> total width 2220)
    counter = s3d.at(s3d.material(s3d.box("counter_shelf", 200, 2200, 60), *STEEL), x=-1110, y=920, z=1020)
    parts.append(counter)

    # Menu light sign on roof (top at z=2640)
    sign_box = s3d.at(s3d.material(s3d.box("menu_sign_box", 1400, 220, 400), *SIGN_LIGHT), y=200, z=2240)
    parts.append(sign_box)

    return s3d.assembly("roadtrip_taco_food_truck", *parts)
