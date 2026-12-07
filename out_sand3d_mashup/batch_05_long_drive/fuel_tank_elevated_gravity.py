"""Elevated desert gravity-feed diesel tank on 4 tall angle-iron legs with fill hose (1850x1150x2750 mm)."""
import sand3d as s3d

TANK_TAN = ("painted_metal", "#C6B692")
STEEL = ("steel", "#52463E")
HOSE = ("rubber", "#222426")


def build():
    parts = []
    for sx in (-620, 620):
        for sy in (-460, 460):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 75, 75, 1920), *STEEL), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cradle_frame", 1420, 1020, 75), *STEEL), z=1850))
    with s3d.facets(22):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank", 920, 1780), *TANK_TAN), x=-890, z=2280, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("vent", 48, 180), *STEEL), x=0, z=2720))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drop_hose", 36, 1280), *HOSE), x=910, z=720))
    asm = s3d.assembly("fuel_tank_elevated_gravity", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
