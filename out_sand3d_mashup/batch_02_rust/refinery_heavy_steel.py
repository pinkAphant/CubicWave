"""Heavy-duty monument steel refinery with reinforced concrete footings 2240x1280x2680 mm."""
import sand3d as s3d

CONCRETE = ("concrete", "#7A7C7E")
TANK = ("steel", "#464C54")
PIPE = ("painted_metal", "#8C3D28")
FIRE = ("light", "#FF5C18")
GAUGE = ("brass", "#C49A3E")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_frame", 2240, 1280, 110), *CONCRETE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cradle_l", 140, 760, 460), *CONCRETE), x=-560, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("cradle_r", 140, 760, 460), *CONCRETE), x=280, z=110))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("boiler_drum", 760, 1299), *TANK), x=-806, z=920, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("catch_drum", 520, 940), *TANK), x=780, z=110))
        parts.append(s3d.at(s3d.material(s3d.tube("exhaust_stack", 220, 170, 1420), *CONCRETE), x=-560, z=1260))
    parts.append(s3d.at(s3d.material(s3d.box("firebox_hearth", 540, 560, 320), *CONCRETE), x=-280, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("firebox_embers", 380, 80, 160), *FIRE), x=-280, y=-290, z=160))
    parts.append(s3d.at(s3d.material(s3d.box("transfer_pipe", 1120, 86, 86), *PIPE), x=280, z=1340))
    return s3d.assembly("refinery_heavy_steel", *parts)
