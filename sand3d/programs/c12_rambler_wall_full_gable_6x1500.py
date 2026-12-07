"""Symmetric full-width rambler gable-end triangle wall with octagonal vent."""
import math
import sand3d as s3d

PINE = ("pine", "#95a193")
BIRCH = ("birch", "#f2efe8")
ALU = ("aluminium", "#dce0e4")
PIECE_META = {"colliderMode": "trimesh"}


def panel(name, pts_xz, y0, y1, material):
    ob = s3d.at(s3d.extrude(name, s3d.poly(pts_xz), y1 - y0), rx=90, y=y1)
    return s3d.material(ob, *material)


def octagon(cx, cz, r):
    return [(cx + r * math.cos(math.radians(22.5 + 45 * i)),
             cz + r * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]


def build():
    parts = [panel("gable_core", [(-2940, 0), (2940, 0), (0, 1470)], -98, 110, PINE),
             panel("verge_chevron", [(-3000, 0), (0, 1500), (3000, 0),
                                     (2700, 0), (0, 1350), (-2700, 0)],
                   -110, 110, BIRCH)]
    for i in range(7):
        z0 = i * 200
        hw = 2940 * (1 - (z0 + 196) / 1470) - 20
        if 400 <= z0 <= 1000:
            spans = [(-hw, -370), (370, hw)]
        else:
            spans = [(-hw, hw)]
        for j, (xa, xb) in enumerate(spans):
            parts.append(s3d.material(
                s3d.at(s3d.box(f"siding_course_{i}_{j}", xb - xa, 16, 196),
                       x=(xa + xb) / 2, y=-102, z=z0), *PINE))
    ring = panel("vent_frame_ring", octagon(0, 700, 340), -106, -70, BIRCH)
    ring = s3d.cut(ring, panel("vent_ring_tool", octagon(0, 700, 280), -116, -60, BIRCH))
    parts.append(ring)
    for i, z in enumerate((585, 655, 725, 795)):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"vent_louver_{i}", 480, 16, 40), y=-92, z=z), *ALU))
    return s3d.assembly("c12_rambler_wall_full_gable_6x1500", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_rambler_wall_full_gable_6x1500.glb")
