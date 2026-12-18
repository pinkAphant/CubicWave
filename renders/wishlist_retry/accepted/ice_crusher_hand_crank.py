"""Vintage chrome and red hand-crank ice crusher seated at z=0."""
import sand3d as s3d

CHROME = ("chrome", "#C0C8D0")
RED = ("painted_metal", "#C43228")
GLASS = ("glass", "#D8EEF4")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("crusher_base", 120, 16), *CHROME), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("catch_cup", 96, 96), *GLASS), z=16))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hopper_body", 108, 104), *RED), z=112))
        parts.append(s3d.at(s3d.material(s3d.cone("hopper_lid", 116, 28, d2=24), *CHROME), z=216))
        parts.append(s3d.at(s3d.material(s3d.cylinder("crank_axle", 16, 44), *CHROME), x=54, z=150, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("crank_grip", 24, 40), *RED), x=94, z=150, ry=90))
    return s3d.assembly("ice_crusher_hand_crank", *parts)
