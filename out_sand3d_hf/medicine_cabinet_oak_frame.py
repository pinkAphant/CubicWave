"""Oak framed mirrored medicine cabinet with open lower ledge 560x160x760mm."""
import sand3d as s3d

W, D, H = 560, 160, 760
OAK = ("oak", "#A57848")
GLASS = ("glass", "#D6E4EC")
BRASS = ("brass", "#CCA03D")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("back_panel", 520, 8, H), *OAK), y=76, z=0))
    for sx, tag in ((-1, "l"), (1, "r")):
        parts.append(s3d.at(s3d.material(
            s3d.box(f"side_panel_{tag}", 16, D, H), *OAK), x=sx * 272, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("top_panel", 520, 152, 30), *OAK), z=730))
    parts.append(s3d.at(s3d.material(s3d.box("ledge_floor", 520, 152, 24), *OAK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("mid_rail", 520, 152, 40), *OAK), z=130))
    for i, z in enumerate((345, 520)):
        parts.append(s3d.at(s3d.material(
            s3d.box(f"interior_shelf_{i}", 520, 148, 8), *OAK), z=z))

    # oak-framed mirror door: two stiles + two rails around the glass
    door_parts = []
    for sx, tag in ((-1, "l"), (1, "r")):
        door_parts.append(s3d.at(s3d.material(
            s3d.box(f"door_stile_{tag}", 30, 28, 584), *OAK), x=sx * 255, y=-58, z=166))
    for tag, z in (("top", 720), ("bottom", 166)):
        door_parts.append(s3d.at(s3d.material(
            s3d.box(f"door_rail_{tag}", 470, 28, 30), *OAK), y=-58, z=z))
    door_parts.append(s3d.at(s3d.material(
        s3d.box("door_glass", 480, 6, 524), *GLASS), y=-63, z=196))
    with s3d.facets(10):
        door_parts.append(s3d.at(s3d.material(
            s3d.sphere("brass_knob", 20), *BRASS), x=232, y=-63, z=458))

    door = s3d.group("mirror_door_leaf", *door_parts)
    s3d.joint("mirror_door", door, on=s3d.bbox(parts[1], "-X-Z"),
              kind="revolute", axis="-Z", range=(0, 105))

    return s3d.assembly("medicine_cabinet_oak_frame", *parts, door)
