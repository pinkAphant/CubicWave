"""Weathered rusted-steel wasteland scavenged ammo chest (820x480x420mm)."""
import sand3d as s3d

BODY = ("pine", "#744834")
TRIM = ("painted_metal", "#3C3E40")
STEEL = ("steel", "#2A2E34")
BRASS = ("brass", "#C89E42")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_l", 90, 480, 48), *STEEL), x=-290, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("skid_r", 90, 480, 48), *STEEL), x=290, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("crate_box", 820, 480, 292), *BODY), z=48))
    parts.append(s3d.at(s3d.material(s3d.box("crate_lid", 838, 498, 80), *TRIM), z=340))
    parts.append(s3d.at(s3d.material(s3d.box("band_l", 48, 504, 360), *STEEL), x=-274, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("band_r", 48, 504, 360), *STEEL), x=273, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("clasp_l", 46, 26, 90), *BRASS), x=-205, y=-250, z=290))
    parts.append(s3d.at(s3d.material(s3d.box("clasp_r", 46, 26, 90), *BRASS), x=205, y=-250, z=290))
    return s3d.assembly("ammo_crate_scrap_wasteland", *parts)
