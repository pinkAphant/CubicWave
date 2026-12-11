"""Standing 1:6 scale female mannequin doll on a round base."""
import sand3d as s3d

SKIN = ("plastic", "#E8C2A8")
HAIR = ("plastic", "#3B2318")
DRESS = ("fabric", "#C94A6B")
BASE = ("plastic", "#2A2D32")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("doll_base", 320, 24), *BASE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("leg_l", 72, 820), *SKIN), x=-85, z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("leg_r", 72, 820), *SKIN), x=85, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("dress_skirt", 340, 220, 420), *DRESS), z=24))
    parts.append(s3d.at(s3d.material(s3d.box("torso", 260, 150, 420), *SKIN), z=444))
    parts.append(s3d.at(s3d.material(s3d.box("bust", 220, 120, 120), *SKIN), z=680))
    parts.append(s3d.at(s3d.material(s3d.box("arm_l", 56, 56, 480), *SKIN), x=-160, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("arm_r", 56, 56, 480), *SKIN), x=160, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("neck", 72, 72, 80), *SKIN), z=864))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("head", 180), *SKIN), z=944))
        parts.append(s3d.at(s3d.material(s3d.sphere("hair_cap", 196), *HAIR), z=960))
    return s3d.assembly("app_1312454a", *parts)
