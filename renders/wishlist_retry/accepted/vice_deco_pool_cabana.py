"""Vice City C12 art_deco_gold pool cabana seated at z=0: cream travertine and brushed brass beachfront pool cabana pavilion with louvered sides and striped roof."""
import sand3d as s3d

TRAV = ("concrete", "#EBE1CE")
BRASS = ("brass", "#D4A843")
TEAL = ("painted_metal", "#2A9D8F")
CORAL = ("painted_metal", "#E76F51")
WATER = ("water", "#48C4C8")


def build():
    parts = []
    # 1800 x 2200 x 2250 mm cabana
    parts.append(s3d.at(s3d.material(s3d.box("pool_deck", 1800, 2200, 120), *TRAV), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("plunge_pool", 1000, 1200, 40), *WATER), x=0, y=-300, z=120))
    # 4 corner columns
    for i, (cx, cy) in enumerate(((-780, -980), (780, -980), (-780, 980), (780, 980))):
        parts.append(s3d.at(s3d.material(s3d.box(f"col_{i}", 120, 120, 1850), *TRAV), x=cx, y=cy, z=120))
        parts.append(s3d.at(s3d.material(s3d.box(f"col_cap_{i}", 160, 160, 60), *BRASS), x=cx, y=cy, z=1970))
    # rear louvered wall
    parts.append(s3d.at(s3d.material(s3d.box("rear_wall", 1440, 60, 1600), *TRAV), y=980, z=120))
    for i in range(6):
        parts.append(s3d.at(s3d.material(s3d.box(f"louver_{i}", 1360, 40, 80), *BRASS), y=940, z=300 + i * 220))
    # striped pitched roof
    parts.append(s3d.at(s3d.material(s3d.box("roof_main", 1800, 2200, 120), *TEAL), z=2030))
    parts.append(s3d.at(s3d.material(s3d.box("roof_ridge", 1800, 300, 100), *CORAL), z=2150))
    return s3d.assembly("vice_deco_pool_cabana", *parts)
