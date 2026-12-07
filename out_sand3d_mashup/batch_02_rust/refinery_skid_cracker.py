"""Skid-mounted mobile oil cracker unit with steel bumper frame 1960x1140x1880 mm."""
import sand3d as s3d

SKID = ("steel", "#383D42")
TANK = ("painted_metal", "#8A6D3B")
PIPE = ("brushed_steel", "#767E86")
FIRE = ("light", "#FF681C")
VALVE = ("painted_metal", "#B83228")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_frame", 1960, 1140, 110), *SKID), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cradle_l", 140, 760, 460), *SKID), x=-490, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("cradle_r", 140, 760, 460), *SKID), x=245, z=110))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("boiler_drum", 760, 1136), *TANK), x=-705, z=920, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("catch_drum", 520, 940), *TANK), x=640, z=110))
        parts.append(s3d.at(s3d.material(s3d.tube("exhaust_stack", 220, 170, 620), *SKID), x=-490, z=1260))
    parts.append(s3d.at(s3d.material(s3d.box("firebox_hearth", 540, 560, 320), *SKID), x=-245, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("firebox_embers", 380, 80, 160), *FIRE), x=-245, y=-290, z=160))
    parts.append(s3d.at(s3d.material(s3d.box("transfer_pipe", 980, 86, 86), *PIPE), x=245, z=1340))
    return s3d.assembly("refinery_skid_cracker", *parts)
