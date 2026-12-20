"""Spun-copper indoor/outdoor watering can with long slender gooseneck spout."""
import sand3d as s3d

COPPER = ("copper", "#C87338")
BRASS = ("brass", "#E0B43E")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cone("can_body", 140, 160, d2=120), *COPPER))
        parts.append(s3d.at(s3d.material(s3d.cylinder("can_neck", 120, 16), *COPPER), z=160))
        # Long slender gooseneck spout + brass rose sprinkler head
        parts.append(s3d.at(s3d.material(s3d.cylinder("spout_pipe", 24, 180), *COPPER), x=60, z=40, ry=65))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spout_rose", 48, 24), *BRASS), x=180, z=110, ry=65))
        # Arched carry handle
        parts.append(s3d.at(s3d.material(s3d.torus("carry_handle", 110, 14), *COPPER), x=-60, z=110, rx=90))
    return s3d.assembly("cozy_watering_can_copper_long", *parts)
