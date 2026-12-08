"""Improvised pressurized fuel-barrel flame-jet trap with bicycle-pump pressurizer."""
import sand3d as s3d

DRUM_RED = ("painted_metal", "#9E2E26")
STEEL = ("steel", "#45494E")
COPPER = ("copper", "#C67B48")


def build():
    parts = []
    # Welded steel cradle frame seated at z=0
    for sx in (-240, 240):
        for sy in (-280, 280):
            parts.append(s3d.at(s3d.material(s3d.box(f"cradle_leg_{sx}_{sy}", 44, 44, 220), *STEEL), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cradle_base", 560, 640, 36), *STEEL), x=0, y=0, z=200))

    # 200L drum tilted on cradle
    with s3d.facets(18):
        drum = s3d.at(s3d.material(s3d.cylinder("fuel_drum", 560, 880), *DRUM_RED), x=0, y=0, z=236, rx=14)
        parts.append(drum)

    # Top bicycle-pump pressurizer handle + copper pilot nozzle pipe
    parts.append(s3d.at(s3d.material(s3d.box("pump_stem", 36, 36, 260), *STEEL), x=0, y=-180, z=960))
    parts.append(s3d.at(s3d.material(s3d.box("pump_handle", 220, 44, 36), *STEEL), x=0, y=-180, z=1200))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pilot_nozzle", 48, 220), *COPPER), x=0, y=260, z=680, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("trip_lever", 24, 180), *COPPER), x=220, y=-160, z=620, ry=-35))

    asm = s3d.assembly("scrap_flame_barrel_trap", *parts)
    min_z = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-min_z) if abs(min_z) > 0.01 else asm
