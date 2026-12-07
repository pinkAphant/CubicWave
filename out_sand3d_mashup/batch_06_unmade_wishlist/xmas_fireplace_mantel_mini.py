"""Tabletop miniature brick fireplace with glowing embers, mantel, and mini stockings (440x160x340 mm)."""
import sand3d as s3d

BRICK = ("ceramic", "#9C3B2B")
WOOD = ("walnut", "#5A3820")
HEARTH = ("concrete", "#42454A")
EMBER = ("light", "#FF6B1A")
RED = ("fabric", "#C42222")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("hearth_slab", 440, 160, 26), *HEARTH), 3),
        s3d.at(s3d.material(s3d.box("pillar_l", 96, 120, 220), *BRICK), x=-140, z=26),
        s3d.at(s3d.material(s3d.box("pillar_r", 96, 120, 220), *BRICK), x=140, z=26),
        s3d.at(s3d.material(s3d.box("firebox_back", 184, 32, 220), *BRICK), y=44, z=26),
        s3d.at(s3d.material(s3d.box("lintel_brick", 376, 120, 52), *BRICK), z=200),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("mantel_shelf", 430, 145, 28), *WOOD), 4), z=252),
        s3d.at(s3d.material(s3d.box("mini_stocking_l", 34, 16, 62), *RED), x=-120, y=-72, z=190),
        s3d.at(s3d.material(s3d.box("mini_stocking_r", 34, 16, 62), *RED), x=120, y=-72, z=190),
    ]
    with s3d.facets(8):
        for i, ex in enumerate((-38, 0, 38)):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"ember_{i}", 36), *EMBER), x=ex, z=32))
    return s3d.assembly("xmas_fireplace_mantel_mini", *parts)
