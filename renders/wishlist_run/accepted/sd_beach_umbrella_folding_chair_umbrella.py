"""Striped folding beach chair with clip-on shade umbrella."""
import sand3d as s3d

STEEL = ("steel", "#C8D0D8")
FABRIC = ("fabric", "#2452B8")
WOOD = ("oak", "#B8844E")
RED = ("fabric", "#D82228")

WIDTH = 920
DEPTH = 880
HEIGHT = 1480


def build():
    parts = []
    # Folding aluminum X-frame legs (z=0..420)
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"leg_f_{sx}", 32, 32, 440), *STEEL), x=sx * 340, y=-260, z=0, rx=-18))
        parts.append(s3d.at(s3d.material(s3d.box(f"leg_b_{sx}", 32, 32, 440), *STEEL), x=sx * 340, y=260, z=0, rx=18))
        parts.append(s3d.at(s3d.material(s3d.box(f"side_rail_{sx}", 32, 560, 32), *STEEL), x=sx * 340, y=0, z=400))
        parts.append(s3d.at(s3d.material(s3d.box(f"back_strut_{sx}", 32, 32, 520), *STEEL), x=sx * 340, y=220, z=420, rx=14))
        parts.append(s3d.at(s3d.material(s3d.box(f"armrest_{sx}", 48, 420, 28), *WOOD), x=sx * 360, y=20, z=580))

    # Fabric sling seat and reclining backrest
    parts.append(s3d.at(s3d.material(s3d.box("sling_seat", 660, 520, 24), *FABRIC), y=0, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("sling_back", 660, 24, 480), *FABRIC), y=240, z=440, rx=14))

    # Clip-on shade umbrella pole + 12-facet striped canopy (top at z=1480)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("umb_pole", 36, 1060), *STEEL), x=340, y=220, z=420))
        parts.append(s3d.at(s3d.material(s3d.cone("umb_canopy", 920, 220, d2=80), *RED), x=340, y=220, z=1260))

    return s3d.assembly("sd_beach_umbrella_folding_chair_umbrella", *parts)
