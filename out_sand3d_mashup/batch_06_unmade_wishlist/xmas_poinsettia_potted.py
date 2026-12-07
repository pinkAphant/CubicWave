"""Gold-foil potted poinsettia plant with layered crimson bracts and yellow buds (260x260x300 mm)."""
import math
import sand3d as s3d

GOLD = ("brass", "#E0B43E")
SOIL = ("soil", "#3B281A")
LEAF = ("leaf", "#1F5E2B")
RED = ("velvet", "#C91C24")
BUD = ("light", "#FFE14D")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.cone("foil_pot", 110, 120, 145), *GOLD))
        parts.append(s3d.at(s3d.material(s3d.cylinder("soil_bed", 132, 12), *SOIL), z=108))
    for i in range(6):
        ang = i * math.pi / 3
        parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box(f"green_leaf_{i}", 95, 42, 8), *LEAF), 3), x=64 * math.cos(ang), y=64 * math.sin(ang), z=155, ry=-18, rz=math.degrees(ang)))
        parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box(f"red_bract_{i}", 84, 38, 8), *RED), 3), x=52 * math.cos(ang + 0.3), y=52 * math.sin(ang + 0.3), z=195, ry=-24, rz=math.degrees(ang + 0.3)))
    with s3d.facets(8):
        for j in range(4):
            ang = j * math.pi / 2
            parts.append(s3d.at(s3d.material(s3d.sphere(f"bud_{j}", 18), *BUD), x=12 * math.cos(ang), y=12 * math.sin(ang), z=205))
    return s3d.assembly("xmas_poinsettia_potted", *parts)
