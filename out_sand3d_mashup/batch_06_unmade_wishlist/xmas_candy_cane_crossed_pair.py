"""Crossed pair of oversized peppermint candy canes tied with red ribbon bow (190x55x240 mm)."""
import math
import sand3d as s3d

WHITE = ("glossy_plastic", "#F7F7F5")
RED = ("glossy_plastic", "#D42222")
BOW = ("velvet", "#B81B24")


def build():
    parts = []
    with s3d.facets(8):
        for side, sgn in (("l", -1), ("r", 1)):
            for i in range(6):
                mat = WHITE if i % 2 == 0 else RED
                z0 = 10 + i * 26
                x0 = sgn * (48 - i * 16)
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"cane_{side}_{i}", 22, 28), *mat), x=x0, z=z0, ry=-sgn * 28))
            for j in range(4):
                ang = math.radians(j * 45)
                hx = sgn * (-30 + 24 * math.cos(ang))
                hz = 175 + 24 * math.sin(ang)
                mat = WHITE if j % 2 == 0 else RED
                parts.append(s3d.at(s3d.material(s3d.sphere(f"hook_{side}_{j}", 22), *mat), x=hx, z=hz))
        parts.append(s3d.at(s3d.material(s3d.sphere("center_bow_knot", 28), *BOW), y=-14, z=95))
        parts.append(s3d.at(s3d.material(s3d.torus("center_bow_l", 44, 12), *BOW), x=-22, y=-16, z=100, rx=90, ry=20))
        parts.append(s3d.at(s3d.material(s3d.torus("center_bow_r", 44, 12), *BOW), x=22, y=-16, z=100, rx=90, ry=-20))
    return s3d.assembly("xmas_candy_cane_crossed_pair", *parts)
