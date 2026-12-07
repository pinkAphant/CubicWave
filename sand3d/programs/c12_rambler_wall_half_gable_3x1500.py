"""Right-triangle half-gable attic wall with raked frieze and through-cut louvered vent."""
import sand3d as s3d

PINE = ("pine", "#95a193")
BIRCH = ("birch", "#f2efe8")
ALU = ("aluminium", "#dce0e4")
PIECE_META = {"colliderMode": "trimesh"}


def panel(name, pts_xz, y0, y1, material):
    ob = s3d.at(s3d.extrude(name, s3d.poly(pts_xz), y1 - y0), rx=90, y=y1)
    return s3d.material(ob, *material)


def build():
    core = panel("half_gable_core", [(-1500, 0), (1500, 0), (1500, 1440), (-1380, 0)], -98, 110, PINE)
    core = s3d.cut(core, s3d.at(s3d.box("vent_core_cut", 340, 260, 240), x=1000, y=0, z=230))
    frieze = panel("rake_frieze", [(-1500, 0), (1500, 1500), (1500, 1350), (-1200, 0)], -110, 110, BIRCH)
    parts = [core, frieze]

    for i in range(6):
        z0 = i * 200
        z1 = z0 + 192
        x_bot = 2 * z0 - 1180
        x_top = 2 * z1 - 1180
        if i in (1, 2):
            parts.append(panel(
                f"siding_course_{i}_0",
                [(x_bot, z0), (772, z0), (772, z1), (x_top, z1)],
                -108, -98, PINE))
            parts.append(panel(
                f"siding_course_{i}_1",
                [(1228, z0), (1490, z0), (1490, z1), (1228, z1)],
                -108, -98, PINE))
        else:
            parts.append(panel(
                f"siding_course_{i}_0",
                [(x_bot, z0), (1490, z0), (1490, z1), (x_top, z1)],
                -108, -98, PINE))

    vframe = s3d.material(
        s3d.at(s3d.box("vent_frame", 440, 36, 340), x=1000, y=-88, z=180), *BIRCH)
    vframe = s3d.cut(vframe, s3d.at(s3d.box("vent_frame_open", 340, 60, 240), x=1000, y=-88, z=230))
    parts.append(vframe)

    for i, z in enumerate((250, 325, 400)):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"vent_louver_{i}", 340, 18, 32), x=1000, y=-88, z=z), *ALU))
    return s3d.assembly("c12_rambler_wall_half_gable_3x1500", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_rambler_wall_half_gable_3x1500.glb")
