"""Steel cage rack holding four red low-grade fuel jerrycans 1180x560x720 mm."""
import sand3d as s3d

RACK = ("steel", "#3E444A")
CAN = ("painted_metal", "#B83228")
CAP = ("plastic", "#242629")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("rack_floor", 1180, 560, 50), *RACK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("rack_back", 1180, 44, 580), *RACK), y=258, z=50))
    for sx in (-410, -140, 140, 410):
        parts.append(s3d.at(s3d.material(s3d.box(f"jerry_{sx}", 220, 380, 480), *CAN), x=sx, z=50))
        parts.append(s3d.at(s3d.material(s3d.box(f"handle_{sx}", 60, 220, 64), *CAN), x=sx, z=530))
        parts.append(s3d.at(s3d.material(s3d.box(f"cap_{sx}", 64, 64, 56), *CAP), x=sx, y=-120, z=530))
    return s3d.assembly("barrel_jerrycan_rack", *parts)
