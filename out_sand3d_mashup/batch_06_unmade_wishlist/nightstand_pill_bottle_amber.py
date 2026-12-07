"""Amber translucent prescription pill bottle with white child-safe ribbed cap (56x56x96 mm)."""
import sand3d as s3d

AMBER = ("glass", "#C86414")
CAP = ("plastic", "#F4F4F0")
LABEL = ("fabric", "#FAF8F2")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("amber_vial", 48, 78), *AMBER))
        parts.append(s3d.at(s3d.material(s3d.cylinder("rx_label", 49, 46), *LABEL), z=16))
        parts.append(s3d.at(s3d.material(s3d.cylinder("safety_cap", 56, 18), *CAP), z=78))
    return s3d.assembly("nightstand_pill_bottle_amber", *parts)
