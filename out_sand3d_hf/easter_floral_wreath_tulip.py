import math
import sand3d as s3d

DIAMETER = 440
DEPTH = 100
TWIG = ("oak", "#7a4e2d")
GREEN = ("plastic", "#4ade80")
PINK = ("plastic", "#f472b6")
YELLOW = ("plastic", "#fde047")
BOW = ("velvet", "#bae6fd")


def build():
    parts = []
    with s3d.facets(8):
        ring = s3d.torus("open_grapevine_twig_ring", 356, 84)
        parts.append(s3d.at(s3d.material(ring, *TWIG), z=220, rx=90))
        for i in range(8):
            a = math.tau * i / 8
            x = round(148 * math.cos(a))
            z = round(220 + 148 * math.sin(a))
            leaf = s3d.wedge(f"spring_leaf_{i}", 28, 12, 58, top=4)
            parts.append(s3d.at(s3d.material(leaf, *GREEN), x=x + (18 if i % 2 else -18), y=-8, z=z - 30, ry=25 if i % 2 else -25))
            head = s3d.cone(f"pastel_tulip_head_{i}", 34, 64, d2=56)
            parts.append(s3d.at(s3d.material(head, *(PINK if i % 2 else YELLOW)), x=x, y=-12, z=z - 4))
    left = s3d.wedge("gingham_bow_left_loop", 76, 20, 52, top=14)
    right = s3d.wedge("gingham_bow_right_loop", 76, 20, 52, top=14)
    parts.append(s3d.at(s3d.material(left, *BOW), x=-38, y=-44, z=45, ry=-18))
    parts.append(s3d.at(s3d.material(right, *BOW), x=38, y=-44, z=45, ry=18))
    parts.append(s3d.at(s3d.material(s3d.box("gingham_bow_knot", 32, 24, 36), *BOW), y=-38, z=42))
    return s3d.assembly("easter_floral_wreath_tulip", *parts)
