"""Spun-copper indoor/outdoor watering can with long slender gooseneck spout."""
import sand3d as s3d

COPPER = ("copper", "#C87338")
BRASS = ("brass", "#E0B43E")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cone("can_body", 150, 170, d2=124), *COPPER))
        parts.append(s3d.at(s3d.material(s3d.torus("carry_handle", 110, 16), *COPPER), z=185, rx=90))
        parts.append(s3d.at(s3d.material(s3d.tube("gooseneck_spout", 34, 22, 240), *COPPER), x=60, z=45, ry=68))
        parts.append(s3d.at(s3d.material(s3d.cone("brass_rose", 24, 42, d2=56), *BRASS), x=215, z=175, ry=68))
    return s3d.assembly("cozy_watering_can_copper_long", *parts)
