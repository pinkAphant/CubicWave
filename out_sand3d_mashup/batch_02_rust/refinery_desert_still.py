"""Sun-baked desert salvage fuel still with corrugated heat shield 1680x1020x1980 mm."""
import sand3d as s3d

SAND_METAL = ("painted_metal", "#9C8462")
STEEL = ("steel", "#4A4E54")
PIPE = ("copper", "#B46F3E")
FIRE = ("light", "#FF6C22")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_frame", 1680, 1020, 110), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cradle_l", 140, 760, 460), *STEEL), x=-420, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("cradle_r", 140, 760, 460), *STEEL), x=210, z=110))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("boiler_drum", 760, 974), *SAND_METAL), x=-604, z=920, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("catch_drum", 520, 940), *SAND_METAL), x=500, z=110))
        parts.append(s3d.at(s3d.material(s3d.tube("exhaust_stack", 220, 170, 720), *STEEL), x=-420, z=1260))
    parts.append(s3d.at(s3d.material(s3d.box("firebox_hearth", 540, 560, 320), *STEEL), x=-210, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("firebox_embers", 380, 80, 160), *FIRE), x=-210, y=-290, z=160))
    parts.append(s3d.at(s3d.material(s3d.box("transfer_pipe", 840, 86, 86), *PIPE), x=210, z=1340))
    parts.append(s3d.at(s3d.material(s3d.box("heat_shield", 1520, 36, 1100), *SAND_METAL), y=450, z=110))
    return s3d.assembly("refinery_desert_still", *parts)
