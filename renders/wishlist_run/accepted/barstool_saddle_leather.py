"""Curved saddle-seat `leather` (#6e442c) barstool seated at z=0 on splayed `steel` (#34383e) H-frame legs."""
import sand3d as s3d

LEATHER = ("leather", "#6E442C")
STEEL = ("steel", "#34383E")


def build():
    parts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 28, 28, 460), *STEEL), x=sx * 186, y=sy * 146, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("footrest", 372, 24, 24), *STEEL), y=-146, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("stretcher", 372, 24, 24), *STEEL), y=146, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("seat_frame", 440, 360, 24), *STEEL), z=460))
    parts.append(s3d.at(s3d.material(s3d.box("saddle_seat", 420, 340, 90), *LEATHER), z=484))
    return s3d.assembly("barstool_saddle_leather", *parts)
