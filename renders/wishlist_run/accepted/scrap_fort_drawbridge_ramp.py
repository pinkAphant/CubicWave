"""scrap_fort_drawbridge_ramp — 1600x2100x2300 mm timber drawbridge gate.

Twin steel A-frame winch towers with overhead chain pulley drum and a heavy oak
plank bridge leaf hinged at the sill via s3d.joint('bridge_winch_hinge',
kind='revolute', axis='X', range=(0, 82)).
"""
import sand3d as s3d

STEEL = ("steel", "#484C52")
OAK = ("oak", "#7A5836")
IRON = ("steel", "#33363B")

W, D, H = 1600, 2100, 2300


def build():
    parts = []
    # sill threshold the bridge leaf hinges on
    parts.append(s3d.material(
        s3d.at(s3d.box("sill_threshold", W, 200, 120), y=-950, z=0), *OAK))

    # twin A-frame winch towers (stepped legs, no booleans)
    for sx, tag in ((-1, "l"), (1, "r")):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"tower_foot_{tag}", 140, 200, 120), x=sx * 720, y=0, z=0), *STEEL))
        parts.append(s3d.material(
            s3d.at(s3d.box(f"tower_leg_{tag}", 120, 120, 2060), x=sx * 720, y=0, z=120), *STEEL))
        parts.append(s3d.material(
            s3d.at(s3d.box(f"tower_cap_{tag}", 160, 160, 120), x=sx * 720, y=0, z=2180), *STEEL))
    # overhead beam + chain pulley drum
    parts.append(s3d.material(
        s3d.at(s3d.box("overhead_beam", 1560, 140, 120), y=0, z=2180), *STEEL))
    with s3d.facets(12):
        parts.append(s3d.material(
            s3d.at(s3d.cylinder("pulley_drum", 220, 300), ry=90, x=-150, y=0, z=2060), *IRON))

    # heavy oak plank bridge leaf, hinged at the sill
    leaf = s3d.material(
        s3d.at(s3d.box("bridge_leaf", 1280, 1900, 90), y=100, z=120), *OAK)
    for i in range(5):
        strap = s3d.material(
            s3d.at(s3d.box(f"leaf_strap_{i}", 1320, 60, 20), y=-700 + i * 400, z=200), *IRON)
        leaf = s3d.join(leaf, strap)
    s3d.joint("bridge_winch_hinge", leaf,
              on=s3d.bbox(parts[0], "+Y+Z"), kind="revolute", axis="X", range=(0, 82))
    parts.append(leaf)

    return s3d.assembly("scrap_fort_drawbridge_ramp", *parts)
