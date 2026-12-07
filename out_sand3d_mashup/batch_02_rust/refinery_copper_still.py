"""Copper-coil salvage moonshine & fuel still on masonry hearth 1560x960x2060 mm."""
import sand3d as s3d

COPPER = ("copper", "#C07842")
STONE = ("rock", "#6C6A66")
TANK = ("painted_metal", "#4C5A4C")
FIRE = ("light", "#FF6A1E")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_frame", 1560, 960, 110), *STONE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cradle_l", 140, 760, 460), *STONE), x=-390, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("cradle_r", 140, 760, 460), *STONE), x=195, z=110))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("boiler_drum", 760, 904), *TANK), x=-561, z=920, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("catch_drum", 520, 940), *TANK), x=440, z=110))
        parts.append(s3d.at(s3d.material(s3d.tube("exhaust_stack", 220, 170, 800), *STONE), x=-390, z=1260))
    parts.append(s3d.at(s3d.material(s3d.box("firebox_hearth", 540, 560, 320), *STONE), x=-195, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("firebox_embers", 380, 80, 160), *FIRE), x=-195, y=-290, z=160))
    parts.append(s3d.at(s3d.material(s3d.box("transfer_pipe", 780, 86, 86), *COPPER), x=195, z=1340))
    return s3d.assembly("refinery_copper_still", *parts)
