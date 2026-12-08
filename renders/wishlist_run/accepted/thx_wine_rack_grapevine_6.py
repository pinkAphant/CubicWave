"""Wrought-iron leaf and vine six-bottle wine rack."""
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 320, 190, 280
IRON = ("steel", "#22252A")
BRASS = ("brass", "#B45309")
BOTTLE = ("glass", "#15803D")


def build():
    parts = []
    for x in (-140, 140):
        parts.append(s3d.at(s3d.material(s3d.box(f"rack_foot_{x}", 40, 190, 20), *IRON), x=x, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"rack_upright_{x}", 20, 20, 260), *IRON), x=x, y=65, z=20))
    parts.append(s3d.at(s3d.material(s3d.box("rack_cradle", 320, 190, 20), *IRON), z=100))
    parts.append(s3d.at(s3d.material(s3d.box("rack_back_rail", 320, 20, 20), *IRON), y=65, z=260))
    with s3d.facets(8):
        for i, x in enumerate((-90, -30, 30, 90)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"merlot_bottle_{i}", 62, 220), *BOTTLE), x=x, y=-20, z=120))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"chardonnay_bottle_{i}", 62, 220), *BOTTLE), x=x, y=20, z=120))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"bottle_collar_{i}", 30, 24), *BRASS), x=x, y=-20, z=340))
    return s3d.assembly("thx_wine_rack_grapevine_6", *parts)
