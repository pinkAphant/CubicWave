"""Heavy-latched Fat Man mini-nuke armored transport casket (960x480x440mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#465242")
TRIM = ("painted_metal", "#D8A828")
STEEL = ("steel", "#2A2E34")
BRASS = ("brass", "#C89E42")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_l", 90, 480, 48), *STEEL), x=-360, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("skid_r", 90, 480, 48), *STEEL), x=360, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("crate_box", 960, 480, 312), *BODY), z=48))
    parts.append(s3d.at(s3d.material(s3d.box("crate_lid", 978, 498, 80), *TRIM), z=360))
    parts.append(s3d.at(s3d.material(s3d.box("band_l", 48, 504, 380), *STEEL), x=-320, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("band_r", 48, 504, 380), *STEEL), x=320, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("clasp_l", 46, 26, 90), *BRASS), x=-240, y=-250, z=310))
    parts.append(s3d.at(s3d.material(s3d.box("clasp_r", 46, 26, 90), *BRASS), x=240, y=-250, z=310))
    return s3d.assembly("ammo_crate_mininuke_casket", *parts)
