"""Modern brass spiral wire tabletop Christmas tree with hanging crystals (280x280x900 mm)."""
import math
import sand3d as s3d

MARBLE = ("marble", "#EAE6DF")
BRASS = ("brass", "#D9AC43")
CRYSTAL = ("glass", "#C8ECFF")
WARM = ("light", "#FFF0B3")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("marble_plinth", 220, 36), *MARBLE))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_rod", 16, 820), *BRASS), z=36))
        for i in range(8):
            z0 = 90 + i * 92
            d = 260 - i * 28
            parts.append(s3d.at(s3d.material(s3d.torus(f"spiral_ring_{i}", d, 10), *BRASS), z=z0, rx=10))
    with s3d.facets(8):
        for i in range(8):
            ang = i * (2 * math.pi / 8)
            r = 115 - (i % 4) * 20
            z0 = 130 + (i % 4) * 180
            parts.append(s3d.at(s3d.material(s3d.sphere(f"crystal_drop_{i}", 24), *CRYSTAL), x=r * math.cos(ang), y=r * math.sin(ang), z=z0))
    parts.append(s3d.at(s3d.material(s3d.sphere("glow_finial", 42), *WARM), z=850))
    return s3d.assembly("xmas_tree_spiral_wire", *parts)
