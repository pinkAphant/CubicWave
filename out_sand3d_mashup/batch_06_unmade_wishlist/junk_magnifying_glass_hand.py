"""Brass-rimmed magnifying glass with turned walnut handle resting flat (190x82x16 mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3820")
BRASS = ("brass", "#DFB13B")
GLASS = ("glass", "#E6F6FA")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.torus("mag_rim", 82, 10), *BRASS), x=-44, z=3))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mag_lens", 72, 6), *GLASS), x=-44, z=5))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ferrule", 16, 18), *BRASS), x=-2, z=8, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cone("walnut_handle", 16, 88, 22), *WALNUT), x=16, z=8, ry=90))
    return s3d.assembly("junk_magnifying_glass_hand", *parts)
