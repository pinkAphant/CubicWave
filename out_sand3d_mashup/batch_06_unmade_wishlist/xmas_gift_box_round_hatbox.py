"""Cylindrical holiday hatbox gift with contrasting lid and ribbon bow (240x240x195 mm)."""
import sand3d as s3d

CREAM = ("fabric", "#F2EAD8")
RED = ("velvet", "#B81D24")
GOLD = ("brass", "#E0B43F")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("hatbox_body", 224, 145), *CREAM))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hatbox_lid", 238, 36), *RED), z=132))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hatbox_band", 228, 24), *GOLD), z=62))
        parts.append(s3d.at(s3d.material(s3d.sphere("hatbox_knot", 26), *GOLD), z=166))
        parts.append(s3d.at(s3d.material(s3d.torus("hatbox_bow_1", 64, 14), *GOLD), z=172, rx=18))
        parts.append(s3d.at(s3d.material(s3d.torus("hatbox_bow_2", 64, 14), *GOLD), z=172, ry=18))
    return s3d.assembly("xmas_gift_box_round_hatbox", *parts)
