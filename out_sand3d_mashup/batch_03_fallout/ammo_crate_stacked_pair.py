"""Stacked pair of military rifle-cartridge steel ammo cans (420x380x480mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#4E5A40")
TRIM = ("painted_metal", "#32382E")
STEEL = ("steel", "#2A2E34")
BRASS = ("brass", "#C89E42")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("lower_can_l", 380, 180, 240), *BODY), y=-96, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_can_r", 380, 180, 240), *BODY), y=96, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("upper_can", 380, 190, 240), *TRIM), z=240, rz=12))
    parts.append(s3d.at(s3d.material(s3d.box("upper_handle", 130, 24, 22), *STEEL), z=480, rz=12))
    return s3d.assembly("ammo_crate_stacked_pair", *parts)
