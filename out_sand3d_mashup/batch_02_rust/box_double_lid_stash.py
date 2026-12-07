"""Wide split-lid clan loot chest with dual clasps and center divider 1520x680x620 mm."""
import sand3d as s3d

WOOD = ("oak", "#9A7046")
TRIM = ("pine", "#BA9060")
IRON = ("steel", "#3C4046")
LOCK = ("brass", "#C29A42")


def build():
    parts = []
    for sx in (-640, 640):
        parts.append(s3d.at(s3d.material(s3d.box(f"skid_{sx}", 110, 640, 60), *IRON), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("crate_body", 1520, 680, 500), *WOOD), z=60))
    parts.append(s3d.at(s3d.material(s3d.box("crate_lid", 1546, 706, 60), *WOOD), z=560))
    parts.append(s3d.at(s3d.material(s3d.box("strap_1", 44, 716, 564), *IRON), x=-577, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("strap_2", 44, 716, 564), *IRON), x=-192, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("strap_3", 44, 716, 564), *IRON), x=192, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("strap_4", 44, 716, 564), *IRON), x=577, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("handle_l", 36, 180, 44), *IRON), x=-778, z=310))
    parts.append(s3d.at(s3d.material(s3d.box("handle_r", 36, 180, 44), *IRON), x=778, z=310))
    parts.append(s3d.at(s3d.material(s3d.box("padlock", 76, 36, 98), *LOCK), y=-358, z=500))
    return s3d.assembly("box_double_lid_stash", *parts)
