"""Small Rust wooden plank storage crate with hinged lid and rope handles 760x520x440 mm."""
import sand3d as s3d

WOOD = ("pine", "#AA8252")
TRIM = ("oak", "#825C36")
IRON = ("steel", "#3D4147")
LOCK = ("brass", "#B58D3D")
ROPE = ("bark", "#6A5034")


def build():
    parts = []
    for sx in (-260, 260):
        parts.append(s3d.at(s3d.material(s3d.box(f"skid_{sx}", 110, 480, 60), *IRON), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("crate_body", 760, 520, 320), *WOOD), z=60))
    parts.append(s3d.at(s3d.material(s3d.box("crate_lid", 786, 546, 60), *WOOD), z=380))
    parts.append(s3d.at(s3d.material(s3d.box("strap_1", 44, 556, 384), *IRON), x=-288, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("strap_2", 44, 556, 384), *IRON), x=288, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("handle_l", 36, 180, 44), *IRON), x=-398, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("handle_r", 36, 180, 44), *IRON), x=398, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("padlock", 76, 36, 98), *LOCK), y=-278, z=320))
    return s3d.assembly("box_small_plank", *parts)
