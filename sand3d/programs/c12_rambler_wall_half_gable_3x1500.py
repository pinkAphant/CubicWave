"""Right-triangle half-gable attic wall with raked frieze and louvered vent."""
import sand3d as s3d

PINE = ("pine", "#95a193")
BIRCH = ("birch", "#f2efe8")
ALU = ("aluminium", "#dce0e4")
PIECE_META = {"colliderMode": "trimesh"}


def panel(name, pts_xz, y0, y1, material):
    ob = s3d.at(s3d.extrude(name, s3d.poly(pts_xz), y1 - y0), rx=90, y=y1)
    return s3d.material(ob, *material)


def build():
    parts = [panel("half_gable_core", [(-1500, 0), (1500, 0), (1500, 1440),
                                       (-1380, 0)], -98, 110, PINE),
             panel("rake_frieze", [(-1500, 0), (1500, 1500), (1500, 1350),
                                   (-1200, 0)], -110, 110, BIRCH)]
    for i in range(7):
        z0 = i * 200
        x0 = 2 * (z0 + 196) - 1470
        if i in (1, 2):
            spans = [(x0, 780), (1220, 1470)]
        else:
            spans = [(x0, 1470)]
        for j, (xa, xb) in enumerate(spans):
            parts.append(s3d.material(
                s3d.at(s3d.box(f"siding_course_{i}_{j}", xb - xa, 16, 196),
                       x=(xa + xb) / 2, y=-102, z=z0), *PINE))
    parts.append(s3d.material(
        s3d.at(s3d.box("vent_frame", 440, 10, 340), x=1000, y=-95, z=180), *BIRCH))
    for i, z in enumerate((260, 340, 420)):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"vent_louver_{i}", 340, 14, 40), x=1000, y=-99, z=z),
            *ALU))
    return s3d.assembly("c12_rambler_wall_half_gable_3x1500", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_rambler_wall_half_gable_3x1500.glb")
