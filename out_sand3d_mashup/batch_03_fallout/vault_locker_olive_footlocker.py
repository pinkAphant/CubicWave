"""Horizontal olive-drab military steel footlocker chest (940x520x440mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#4C583E")
TRIM = ("painted_metal", "#2C3028")
STEEL = ("steel", "#262A2E")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("chest_body", 940, 520, 350), *BODY), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("chest_lid", 956, 536, 90), *TRIM), z=350))
    parts.append(s3d.at(s3d.material(s3d.box("latch_l", 54, 24, 90), *CHROME), x=-235, y=-268, z=300))
    parts.append(s3d.at(s3d.material(s3d.box("latch_r", 54, 24, 90), *CHROME), x=235, y=-268, z=300))
    parts.append(s3d.at(s3d.material(s3d.box("handle_l", 24, 140, 32), *STEEL), x=-482, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("handle_r", 24, 140, 32), *STEEL), x=482, z=220))
    return s3d.assembly("vault_locker_olive_footlocker", *parts)
