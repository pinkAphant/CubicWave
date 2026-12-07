"""Straight deep-bowl wall with sixteen-segment transition, cobalt tile and bullnose coping."""
import math
import sand3d as s3d

W, D, H = 3000, 3000, 2400
FLOOR_Z, R, VERT = 200, 1800, 400
LIP_Y = 300
CONCRETE = ("concrete", "#d6d2c6")
PALE = ("concrete", "#ebe8df")
TILE = ("ceramic", "#0077e6")

PIECE_META = {"colliderMode": "trimesh"}


def build():
    curve = []
    for i in range(17):
        a = math.radians(90 * i / 16)
        curve.append((-1500 + round(R * math.sin(a)), FLOOR_Z + round(R * (1 - math.cos(a)))))
    yz = [(-1500, 0), (1500, 0), (1500, H), (LIP_Y, H), (LIP_Y, FLOOR_Z + R)] + list(reversed(curve[:-1]))
    body = s3d.at(s3d.extrude("sixteen_segment_deep_bowl_wall", s3d.poly([(-z, y) for y, z in yz]), W), ry=90, x=-W // 2)
    parts = [s3d.material(body, *CONCRETE)]
    parts.append(s3d.material(s3d.at(s3d.box("cobalt_pool_tile_band", W - 40, 30, 140), y=280, z=2170), *TILE))
    with s3d.facets(12):
        for i in range(10):
            block = s3d.at(s3d.cylinder(f"twelve_sided_bullnose_coping_block_{i + 1:02d}", 140, 280), ry=90, x=-1490 + i * 300, y=270, z=2320)
            parts.append(s3d.material(block, *PALE))
    return s3d.assembly("c12_skate_deep_bowl_wall_3x3", *parts)
