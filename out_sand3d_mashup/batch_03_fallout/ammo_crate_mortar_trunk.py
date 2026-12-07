"""Metal-banded wooden mortar-round ordnance trunk (980x500x460mm)."""
import sand3d as s3d

BODY = ("pine", "#7C603E")
TRIM = ("painted_metal", "#2E3236")
STEEL = ("steel", "#2A2E34")
BRASS = ("brass", "#C89E42")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_l", 90, 500, 48), *STEEL), x=-370, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("skid_r", 90, 500, 48), *STEEL), x=370, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("crate_box", 980, 500, 332), *BODY), z=48))
    parts.append(s3d.at(s3d.material(s3d.box("crate_lid", 998, 518, 80), *TRIM), z=380))
    parts.append(s3d.at(s3d.material(s3d.box("band_l", 48, 524, 400), *STEEL), x=-327, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("band_r", 48, 524, 400), *STEEL), x=326, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("clasp_l", 46, 26, 90), *BRASS), x=-245, y=-260, z=330))
    parts.append(s3d.at(s3d.material(s3d.box("clasp_r", 46, 26, 90), *BRASS), x=245, y=-260, z=330))
    return s3d.assembly("ammo_crate_mortar_trunk", *parts)
