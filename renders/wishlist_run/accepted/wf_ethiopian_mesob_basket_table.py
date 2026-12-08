"""Colorful Ethiopian woven mesob hourglass communal feast basket (680x680x780mm)."""
import sand3d as s3d

MAGENTA = ("fabric", "#E0287A")
GOLD = ("fabric", "#F5C518")
GREEN = ("fabric", "#24A148")
REED = ("pine", "#C89B5A")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cone("mesob_base", 420, 260, 680), *REED))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mesob_waist", 220, 180), *GOLD), z=260))
        parts.append(s3d.at(s3d.material(s3d.cone("mesob_belly", 220, 220, 680), *MAGENTA), z=440))
        parts.append(s3d.at(s3d.material(s3d.cone("mesob_crown", 680, 120, 120), *GREEN), z=660))
    return s3d.assembly("wf_ethiopian_mesob_basket_table", *parts)
