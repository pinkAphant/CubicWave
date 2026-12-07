"""Porcelain and gold angel tree topper with halo, wings, and glowing lantern (180x110x260 mm)."""
import sand3d as s3d

GOWN = ("snow", "#F7F4EC")
GOLD = ("brass", "#E0B43E")
SKIN = ("birch", "#F2CCB0")
GLOW = ("light", "#FFE270")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cone("angel_gown", 120, 175, 42), *GOWN))
        parts.append(s3d.at(s3d.material(s3d.sphere("angel_head", 42), *SKIN), z=172))
        parts.append(s3d.at(s3d.material(s3d.torus("angel_halo", 54, 8), *GOLD), z=224, rx=15))
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("wing_l", 78, 12, 110), *GOLD), 4), x=-48, y=28, z=115, ry=18))
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("wing_r", 78, 12, 110), *GOLD), 4), x=48, y=28, z=115, ry=-18))
    parts.append(s3d.at(s3d.material(s3d.cylinder("lantern", 22, 34), *GLOW), y=-56, z=112))
    return s3d.assembly("xmas_angel_tree_topper", *parts)
