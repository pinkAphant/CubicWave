"""Large horizontal crude-oil reserve tank on concrete piers with top hatch 2040x1120x1580 mm."""
import sand3d as s3d

PIER = ("concrete", "#7A7C7E")
TANK = ("painted_metal", "#4C5862")
STEEL = ("steel", "#383D43")
VALVE = ("painted_metal", "#B8342A")


def build():
    parts = []
    for sx in (-660, 660):
        parts.append(s3d.at(s3d.material(s3d.box(f"pier_{sx}", 240, 920, 560), *PIER), x=sx, z=0))
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("main_tank", 960, 1880), *TANK), x=-940, z=920, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_hatch", 340, 180), *STEEL), z=1400))
    parts.append(s3d.at(s3d.material(s3d.box("outlet_valve", 160, 160, 160), *VALVE), x=980, z=780))
    return s3d.assembly("barrel_crude_cistern", *parts)
