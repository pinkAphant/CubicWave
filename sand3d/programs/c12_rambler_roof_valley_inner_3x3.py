"""Intersecting L-wing roof slopes with a stepped metal valley channel."""
import sand3d as s3d
from c12_rambler_common import box

ROOF = ("painted_metal", "#373e45")
FLASHING = ("brushed_steel", "#aeb5bc")
PIECE_META = {"colliderMode": "trimesh"}


def build():
    a = s3d.material(s3d.wedge("roof_slope_a", 3000, 3000, 1500), *ROOF)
    b = s3d.material(s3d.at(s3d.wedge("roof_slope_b", 3000, 3000, 1500), rz=180), *ROOF)
    parts = [a, b]
    for i in range(10):
        p = -1350 + i * 300
        parts.append(box("w_valley_flashing", 300, 300, 30, FLASHING, x=p, y=p, z=20))
        parts.append(box("valley_upstand", 40, 300, 60, FLASHING, x=p - 120, y=p, z=20))
    return s3d.assembly("c12_rambler_roof_valley_inner_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_rambler_roof_valley_inner_3x3.glb")
