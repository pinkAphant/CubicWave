"""Welded scrap-plate boiler refinery with overhead catch drum 1780x1080x2320 mm."""
import sand3d as s3d

RUST = ("painted_metal", "#84422A")
STEEL = ("steel", "#44494F")
PIPE = ("painted_metal", "#5C646B")
FIRE = ("light", "#FF5414")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_frame", 1780, 1080, 110), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cradle_l", 140, 760, 460), *STEEL), x=-445, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("cradle_r", 140, 760, 460), *STEEL), x=222, z=110))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("boiler_drum", 760, 1032), *RUST), x=-640, z=920, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("catch_drum", 520, 940), *RUST), x=550, z=110))
        parts.append(s3d.at(s3d.material(s3d.tube("exhaust_stack", 220, 170, 1060), *STEEL), x=-445, z=1260))
    parts.append(s3d.at(s3d.material(s3d.box("firebox_hearth", 540, 560, 320), *STEEL), x=-223, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("firebox_embers", 380, 80, 160), *FIRE), x=-223, y=-290, z=160))
    parts.append(s3d.at(s3d.material(s3d.box("transfer_pipe", 890, 86, 86), *PIPE), x=222, z=1340))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("overhead_drum", 440, 820), *RUST), x=-200, z=1680, ry=90))
    return s3d.assembly("refinery_scrap_boiler", *parts)
