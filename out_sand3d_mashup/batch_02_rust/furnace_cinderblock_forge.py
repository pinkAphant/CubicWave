"""Stacked cinderblock backyard forge with steel hood and ash pan 1120x840x1580 mm."""
import sand3d as s3d

BLOCK = ("concrete", "#7E8082")
HOOD = ("painted_metal", "#454A50")
EMBER = ("light", "#FF5B1A")
IRON = ("steel", "#33363A")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("hearth_slab", 1120, 840, 120), *BLOCK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("side_wall_l", 200, 760, 640), *BLOCK), x=-440, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("side_wall_r", 200, 760, 640), *BLOCK), x=440, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("back_wall", 680, 200, 640), *BLOCK), y=280, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("ash_pan", 640, 520, 80), *IRON), y=-60, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("forge_coals", 560, 440, 90), *EMBER), y=-60, z=200))
    parts.append(s3d.at(s3d.material(s3d.box("hood_canopy", 1080, 800, 260), *HOOD), z=760))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.tube("hood_stack", 260, 210, 560), *HOOD), y=120, z=1020))
    return s3d.assembly("furnace_cinderblock_forge", *parts)
