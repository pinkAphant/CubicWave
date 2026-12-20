"""Wall-or-counter UV toothbrush sanitizer pod with hinged cover."""
import sand3d as s3d

WHITE = ("plastic", "#EAECEF")
DARK = ("plastic", "#23262C")
UV = ("light", "#8A4DFF")


def build():
    parts = []
    # Base tray (142 x 54 x 16)
    base = s3d.at(s3d.material(s3d.box("sanitizer_base", 142, 54, 16), *DARK), z=0)
    parts.append(base)

    # Rear spine wall (142 x 14 x 76 at y=+20, z=16..92)
    rear_wall = s3d.at(s3d.material(s3d.box("sanitizer_rear_wall", 142, 14, 76), *WHITE), y=20, z=16)
    parts.append(rear_wall)

    # Left & right side walls (14 x 40 x 76 at x=+-64, y=-7, z=16..92)
    left_wall = s3d.at(s3d.material(s3d.box("sanitizer_left_wall", 14, 40, 76), *WHITE), x=-64, y=-7, z=16)
    right_wall = s3d.at(s3d.material(s3d.box("sanitizer_right_wall", 14, 40, 76), *WHITE), x=64, y=-7, z=16)
    parts.extend([left_wall, right_wall])

    # Internal UV-C bar (104 x 10 x 10 at z=32)
    uv_bar = s3d.at(s3d.material(s3d.box("uv_c_bar", 104, 10, 10), *UV), y=8, z=32)
    parts.append(uv_bar)

    # Hinged front cover (110 x 12 x 76 at y=-21, z=16..92)
    cover = s3d.at(s3d.material(s3d.box("uv_front_cover", 110, 12, 76), *WHITE), y=-21, z=16)
    hinge = s3d.joint(
        "uv_san_hinge",
        cover,
        on=s3d.bbox(base, "-Y-Z"),
        kind="revolute",
        axis="X",
        range=(0, 95),
    )
    parts.append(hinge)

    return s3d.assembly("uv_toothbrush_sanitizer", *parts)
