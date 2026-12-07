"""Symmetric full-width rambler gable-end triangle wall with through-cut octagonal vent."""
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
    core = panel("gable_core", [(-2940, 0), (2940, 0), (0, 1470)], -98, 110, PINE)
    core = s3d.cut(core, panel("vent_core_cut", octagon(0, 700, 280), -120, 130, PINE))
    chevron = panel("verge_chevron", [(-3000, 0), (0, 1500), (3000, 0),
                                      (2700, 0), (0, 1350), (-2700, 0)], -110, 110, BIRCH)
    parts = [core, chevron]

    for i in range(6):
        z0 = i * 200
        z1 = z0 + 192
        hw_bot = 2680 * (1.0 - z0 / 1340.0)
        hw_top = 2680 * (1.0 - z1 / 1340.0)
        if hw_top < 40:
            continue
        if 400 <= z0 <= 900:
            parts.append(panel(
                f"siding_course_{i}_0",
                [(-hw_bot, z0), (-365, z0), (-365, z1), (-hw_top, z1)],
                -108, -98, PINE))
            parts.append(panel(
                f"siding_course_{i}_1",
                [(365, z0), (hw_bot, z0), (hw_top, z1), (365, z1)],
                -108, -98, PINE))
        else:
            parts.append(panel(
                f"siding_course_{i}_0",
                [(-hw_bot, z0), (hw_bot, z0), (hw_top, z1), (-hw_top, z1)],
                -108, -98, PINE))

    ring = panel("vent_frame_ring", octagon(0, 700, 340), -106, -70, BIRCH)
    ring = s3d.cut(ring, panel("vent_ring_tool", octagon(0, 700, 280), -116, -60, BIRCH))
    parts.append(ring)

    for i, z in enumerate((585, 655, 725, 795)):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"vent_louver_{i}", 480, 16, 36), y=-88, z=z), *ALU))
    return s3d.assembly("c12_rambler_wall_full_gable_6x1500", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_rambler_wall_full_gable_6x1500.glb")
