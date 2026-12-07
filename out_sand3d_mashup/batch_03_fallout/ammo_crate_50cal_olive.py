"""Classic olive-drab .50-caliber steel military ammo box (360x190x240mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#4A563C")
TRIM = ("painted_metal", "#2C3226")
STEEL = ("steel", "#2A2E34")
BRASS = ("brass", "#C89E42")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("can_body", 360, 190, 200), *BODY), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("can_lid", 374, 204, 40), *TRIM), z=200))
    parts.append(s3d.at(s3d.material(s3d.box("front_latch", 36, 22, 86), *STEEL), x=186, z=130))
    parts.append(s3d.at(s3d.material(s3d.box("top_handle", 140, 24, 24), *STEEL), z=240))
    return s3d.assembly("ammo_crate_50cal_olive", *parts)
