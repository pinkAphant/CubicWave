"""Padded Enclave obsidian-steel energy-cell tactical case (720x460x340mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#22262C")
TRIM = ("painted_metal", "#B83C28")
STEEL = ("steel", "#2A2E34")
BRASS = ("brass", "#C89E42")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_l", 90, 460, 48), *STEEL), x=-240, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("skid_r", 90, 460, 48), *STEEL), x=240, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("crate_box", 720, 460, 212), *BODY), z=48))
    parts.append(s3d.at(s3d.material(s3d.box("crate_lid", 738, 478, 80), *TRIM), z=260))
    parts.append(s3d.at(s3d.material(s3d.box("band_l", 48, 484, 280), *STEEL), x=-240, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("band_r", 48, 484, 280), *STEEL), x=240, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("clasp_l", 46, 26, 90), *BRASS), x=-180, y=-240, z=210))
    parts.append(s3d.at(s3d.material(s3d.box("clasp_r", 46, 26, 90), *BRASS), x=180, y=-240, z=210))
    return s3d.assembly("ammo_crate_enclave_energy", *parts)
