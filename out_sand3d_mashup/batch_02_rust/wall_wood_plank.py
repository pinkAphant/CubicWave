"""Timber log-and-plank base wall segment with diagonal cross bracing 2600x240x2600 mm."""
import sand3d as s3d

WOOD = ("oak", "#946A42")
FRAME = ("walnut", "#6E4C30")
IRON = ("steel", "#3D4147")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("sole_plate", 2600, 240, 120), *FRAME), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("top_plate", 2600, 240, 120), *FRAME), z=2480))
    parts.append(s3d.at(s3d.material(s3d.box("plank_skin", 2560, 120, 2360), *WOOD), z=120))
    for px in range(-1180, 1220, 590):
        parts.append(s3d.at(s3d.material(s3d.box(f"stud_{px}", 110, 240, 2360), *FRAME), x=px, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("iron_strap_1", 2500, 28, 60), *IRON), y=-126, z=640))
    parts.append(s3d.at(s3d.material(s3d.box("iron_strap_2", 2500, 28, 60), *IRON), y=-126, z=1860))
    return s3d.assembly("wall_wood_plank", *parts)
