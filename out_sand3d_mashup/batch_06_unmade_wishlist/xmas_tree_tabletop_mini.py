"""Mini tabletop pine tree in burlap-wrapped pot with gold star (200x200x360 mm)."""
import math
import sand3d as s3d

BURLAP = ("fabric", "#B8956A")
CORD = ("fabric", "#8C2D2D")
PINE = ("leaf", "#236B36")
GOLD = ("light", "#FFD84D")
RED = ("glossy_plastic", "#D42A2A")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.cone("burlap_pot", 85, 80, 105), *BURLAP))
        parts.append(s3d.at(s3d.material(s3d.torus("burlap_tie", 98, 10), *CORD), z=56))
        for i, (d1, h, d2, z0) in enumerate([(190, 120, 40, 75), (140, 105, 30, 155), (90, 95, 0, 225)]):
            parts.append(s3d.at(s3d.material(s3d.cone(f"mini_tier_{i}", d1, h, d2), *PINE), z=z0))
    with s3d.facets(8):
        for i in range(6):
            ang = i * math.pi / 3
            r = 68 - (i % 2) * 22
            z0 = 105 + (i % 2) * 75
            parts.append(s3d.at(s3d.material(s3d.sphere(f"mini_bauble_{i}", 18), *(RED if i % 2 == 0 else GOLD)), x=r * math.cos(ang), y=r * math.sin(ang), z=z0))
    parts.append(s3d.at(s3d.material(s3d.box("top_star_a", 34, 12, 34), *GOLD), z=315, ry=45))
    parts.append(s3d.at(s3d.material(s3d.box("top_star_b", 34, 12, 34), *GOLD), z=315))
    return s3d.assembly("xmas_tree_tabletop_mini", *parts)
