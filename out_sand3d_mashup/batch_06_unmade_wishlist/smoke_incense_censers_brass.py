"""Footed brass tripod incense censer bowl with pierced dome lid (110x110x130 mm)."""
import math
import sand3d as s3d

BRASS = ("brass", "#D9AC3C")
DARK = ("steel", "#23262C")


def build():
    parts = []
    with s3d.facets(12):
        for i in range(3):
            ang = i * (2 * math.pi / 3)
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"censer_leg_{i}", 14, 28), *BRASS), x=32 * math.cos(ang), y=32 * math.sin(ang), z=0))
        parts.append(s3d.at(s3d.material(s3d.sphere("censer_bowl", 96), *BRASS), z=16))
        parts.append(s3d.at(s3d.material(s3d.cone("censer_lid", 82, 46, 18), *BRASS), z=74))
        parts.append(s3d.at(s3d.material(s3d.sphere("lid_finial", 18), *BRASS), z=114))
    return s3d.assembly("smoke_incense_censers_brass", *parts)
