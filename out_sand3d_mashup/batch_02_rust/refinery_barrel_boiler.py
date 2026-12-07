"""Classic Rust small oil refinery with horizontal drum boiler and firebox 1840x1020x2180 mm."""
import sand3d as s3d

TANK = ("painted_metal", "#7A3D28")
STEEL = ("steel", "#40454B")
PIPE = ("copper", "#B06D3E")
FIRE = ("light", "#FF5C18")
VALVE = ("painted_metal", "#C23228")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_frame", 1840, 1020, 110), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cradle_l", 140, 760, 460), *STEEL), x=-460, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("cradle_r", 140, 760, 460), *STEEL), x=230, z=110))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("boiler_drum", 760, 1067), *TANK), x=-662, z=920, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("catch_drum", 520, 940), *TANK), x=580, z=110))
        parts.append(s3d.at(s3d.material(s3d.tube("exhaust_stack", 220, 170, 920), *STEEL), x=-460, z=1260))
    parts.append(s3d.at(s3d.material(s3d.box("firebox_hearth", 540, 560, 320), *STEEL), x=-230, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("firebox_embers", 380, 80, 160), *FIRE), x=-230, y=-290, z=160))
    parts.append(s3d.at(s3d.material(s3d.box("transfer_pipe", 920, 86, 86), *PIPE), x=230, z=1340))
    return s3d.assembly("refinery_barrel_boiler", *parts)
