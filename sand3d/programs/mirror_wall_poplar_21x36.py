"""Framed poplar wall mirror (534 x 33 x 914 mm), centered at X=0 with rabbeted mirror and plywood backer.

Piece ID: `mirror_wall_poplar_21x36`
Target bounding-box extents (sorted mm): 33 x 534 x 914 mm (floor seated at z = 0)
Articulation: static rigid assembly
"""
import sand3d as s3d

POPLAR = ("birch", "#E9E1CF")
MIRROR = ("chrome", "#D6DBE0")
PLY = ("birch", "#C9A97A")


def _part(name: str, x0: int, y0: int, z0: int, x1: int, y1: int, z1: int, mat):
    ob = s3d.box(name, x1 - x0, y1 - y0, z1 - z0)
    s3d.at(ob, x=x0, y=y0, z=z0, anchor="-X-Y-Z")
    return s3d.material(ob, *mat)


def build():
    frame = _part("mirror_frame", -267, -16, 0, 267, 3, 914, POPLAR)
    sight = s3d.box("mirror_sight_cut", 382, 59, 762)
    s3d.at(sight, x=-191, y=-36, z=76, anchor="-X-Y-Z")

    rabbet = s3d.box("mirror_rabbet_cut", 394, 26, 774)
    s3d.at(rabbet, x=-197, y=-3, z=70, anchor="-X-Y-Z")
    frame = s3d.cut(frame, sight, rabbet)

    glass = _part("mirror_glass", -197, -3, 70, 197, 7, 844, MIRROR)
    backer = _part("mirror_backer", -216, 7, 51, 216, 17, 863, PLY)

    return s3d.assembly("mirror_wall_poplar_21x36", frame, glass, backer)
