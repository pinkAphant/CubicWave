"""High-pressure cylindrical condenser rig with triple gauge manifold 1920x1040x2100 mm."""
import sand3d as s3d

TANK = ("painted_metal", "#3E5260")
STEEL = ("steel", "#393E44")
BRASS = ("brass", "#C69D42")
PIPE = ("chrome", "#AEB6BE")
FIRE = ("light", "#FF601A")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_frame", 1920, 1040, 110), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cradle_l", 140, 760, 460), *STEEL), x=-480, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("cradle_r", 140, 760, 460), *STEEL), x=240, z=110))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("boiler_drum", 760, 1113), *TANK), x=-691, z=920, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("catch_drum", 520, 940), *TANK), x=620, z=110))
        parts.append(s3d.at(s3d.material(s3d.tube("exhaust_stack", 220, 170, 840), *STEEL), x=-480, z=1260))
    parts.append(s3d.at(s3d.material(s3d.box("firebox_hearth", 540, 560, 320), *STEEL), x=-240, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("firebox_embers", 380, 80, 160), *FIRE), x=-240, y=-290, z=160))
    parts.append(s3d.at(s3d.material(s3d.box("transfer_pipe", 960, 86, 86), *PIPE), x=240, z=1340))
    for gx in (-200, 0, 200):
        parts.append(s3d.at(s3d.material(s3d.box(f"gauge_{gx}", 90, 60, 110), *BRASS), x=gx, y=-420, z=1100))
    return s3d.assembly("refinery_pressure_condenser", *parts)
