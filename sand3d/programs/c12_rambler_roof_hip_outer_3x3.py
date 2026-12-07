"""Outside-corner hip roof with an offset high corner and continuous eaves."""
import sand3d as s3d
from c12_rambler_common import box

ROOF = ("painted_metal", "#373e45")
CAP = ("painted_metal", "#2c3238")
BIRCH = ("birch", "#f4f2ec")
GUTTER = ("aluminium", "#aeb5bc")
PIECE_META = {"colliderMode": "trimesh"}


def build():
    low = s3d.poly([(-1500, -1500), (1500, -1500), (1500, 1500), (-1500, 1500)])
    high = s3d.at(s3d.poly([(1480, 1480), (1500, 1480), (1500, 1500), (1480, 1500)]), z=1470)
    shell = s3d.material(s3d.loft("hip_roof_shell", low, high), *ROOF)
    parts = [shell,
             box("hip_crown", 20, 20, 30, CAP, x=1490, y=1490, z=1470),
             box("front_fascia", 3000, 60, 180, BIRCH, y=-1470),
             box("left_fascia", 60, 2880, 180, BIRCH, x=-1470),
             box("front_gutter", 3000, 80, 100, GUTTER, y=-1460, z=80),
             box("left_gutter", 80, 2840, 100, GUTTER, x=-1460, z=80)]
    return s3d.assembly("c12_rambler_roof_hip_outer_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_rambler_roof_hip_outer_3x3.glb")
