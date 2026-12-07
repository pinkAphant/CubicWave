"""Framed wooden plank base door with iron strap hinges and keylock 1120x220x2180 mm."""
import sand3d as s3d

WOOD = ("oak", "#946A42")
FRAME = ("pine", "#7A5533")
IRON = ("steel", "#3B3E42")
LOCK = ("brass", "#C49A42")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("threshold", 1120, 220, 48), *FRAME), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_l", 110, 220, 2132), *FRAME), x=-505, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_r", 110, 220, 2132), *FRAME), x=505, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("lintel", 1120, 220, 130), *FRAME), z=2050))
    parts.append(s3d.at(s3d.material(s3d.box("door_leaf", 884, 62, 1990), *WOOD), z=52))
    parts.append(s3d.at(s3d.material(s3d.box("cross_brace_top", 824, 28, 120), *WOOD), y=-38, z=1750))
    parts.append(s3d.at(s3d.material(s3d.box("cross_brace_bot", 824, 28, 120), *WOOD), y=-38, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("hinge_top", 240, 20, 48), *IRON), x=-322, y=-40, z=1770))
    parts.append(s3d.at(s3d.material(s3d.box("hinge_bot", 240, 20, 48), *IRON), x=-322, y=-40, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("keylock", 90, 44, 120), *LOCK), x=322, y=-46, z=1020))
    return s3d.assembly("door_wooden_plank", *parts)
