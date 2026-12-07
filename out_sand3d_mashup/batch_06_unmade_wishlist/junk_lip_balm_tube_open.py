"""Twisted-up cylindrical lip balm tube with uncapped lid resting beside it (55x25x76 mm)."""
import sand3d as s3d

TUBE = ("plastic", "#2A72B8")
RING = ("plastic", "#D42626")
BALM = ("snow", "#F6E8C8")
CAP = ("plastic", "#F2F2EE")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.cylinder("balm_twist", 18, 12), *RING))
        parts.append(s3d.at(s3d.material(s3d.cylinder("balm_body", 18, 44), *TUBE), z=12))
        parts.append(s3d.at(s3d.material(s3d.cylinder("balm_stick", 13, 18), *BALM), z=56))
        parts.append(s3d.at(s3d.material(s3d.cylinder("balm_cap", 19, 26), *CAP), x=28, z=0))
    return s3d.assembly("junk_lip_balm_tube_open", *parts)
