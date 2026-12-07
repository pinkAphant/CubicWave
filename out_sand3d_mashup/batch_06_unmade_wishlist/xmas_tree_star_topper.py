"""Glowing 3D five-pointed Christmas tree star topper with brass spiral coil (200x60x240 mm)."""
import math
import sand3d as s3d

GOLD = ("brass", "#E5B940")
GLOW = ("light", "#FFE870")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.cone("coil_base", 46, 65, 22), *GOLD))
        parts.append(s3d.at(s3d.material(s3d.sphere("star_hub", 56), *GLOW), z=120))
        for i in range(5):
            ang = math.radians(90 + i * 72)
            px = 46 * math.cos(ang)
            pz = 148 + 46 * math.sin(ang)
            parts.append(s3d.at(s3d.material(s3d.cone(f"star_ray_{i}", 34, 68, 0), *GLOW), x=px, z=pz, ry=math.degrees(math.atan2(px, pz - 148))))
    return s3d.assembly("xmas_tree_star_topper", *parts)
