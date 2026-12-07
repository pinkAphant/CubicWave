"""Twin-handle glowing-latch plasma-cartridge storage chest (760x460x400mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#262B32")
TRIM = ("painted_metal", "#42F0FF")
STEEL = ("steel", "#2A2E34")
BRASS = ("brass", "#C89E42")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_l", 90, 460, 48), *STEEL), x=-260, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("skid_r", 90, 460, 48), *STEEL), x=260, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("crate_box", 760, 460, 272), *BODY), z=48))
    parts.append(s3d.at(s3d.material(s3d.box("crate_lid", 778, 478, 80), *TRIM), z=320))
    parts.append(s3d.at(s3d.material(s3d.box("band_l", 48, 484, 340), *STEEL), x=-254, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("band_r", 48, 484, 340), *STEEL), x=253, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("clasp_l", 46, 26, 90), *BRASS), x=-190, y=-240, z=270))
    parts.append(s3d.at(s3d.material(s3d.box("clasp_r", 46, 26, 90), *BRASS), x=190, y=-240, z=270))
    return s3d.assembly("ammo_crate_plasma_chest", *parts)
