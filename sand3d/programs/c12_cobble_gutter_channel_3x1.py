"""Linear trench drain with dished granite gutter borders and slotted grate."""
import sand3d as s3d

GRANITE = ("rock", "#8e8a82")
PAN = ("steel", "#4a5058")
GRATE = ("steel", "#757d86")
PIECE_META = {"colliderMode": "trimesh"}


def build():
    parts = []
    for sign, tag in ((-1, "south"), (1, "north")):
        border = s3d.material(
            s3d.at(s3d.box(f"{tag}_gutter_border", 3000, 180, 120), y=sign * 210),
            *GRANITE)
        parts.append(s3d.chamfer(border, 15))
    parts.append(s3d.material(
        s3d.at(s3d.box("trench_pan", 3000, 240, 60), z=0), *PAN))
    grate = s3d.material(
        s3d.at(s3d.box("trench_grate", 3000, 240, 20), z=60), *GRATE)
    for i in range(8):
        grate = s3d.cut(grate, s3d.at(s3d.box(f"slot_tool_{i}", 140, 160, 40),
                                       x=-1260 + i * 360, z=50))
    parts.append(grate)
    return s3d.assembly("c12_cobble_gutter_channel_3x1", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_cobble_gutter_channel_3x1.glb")
