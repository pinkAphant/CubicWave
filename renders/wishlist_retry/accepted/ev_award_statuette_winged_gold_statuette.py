"""Stylized low-poly winged gold award statuette on marble pedestal (240x240x480mm)."""
import sand3d as s3d

MARBLE = ("marble", "#222428")
GOLD = ("brass", "#e8c038")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("pedestal_base", 240, 36), *MARBLE))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_column", 140, 110), *MARBLE), z=36))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_cap", 200, 28), *MARBLE), z=146))
        # Stylized faceted geometric winged figure
        parts.append(s3d.at(s3d.material(s3d.cone("figure_robe", 110, 150, d2=48), *GOLD), z=174))
        parts.append(s3d.at(s3d.material(s3d.sphere("figure_head", 56), *GOLD), z=324))
        parts.append(s3d.at(s3d.material(s3d.wedge("wing_left", 96, 20, 120), *GOLD), x=-62, z=298, ry=-22))
        parts.append(s3d.at(s3d.material(s3d.wedge("wing_right", 96, 20, 120), *GOLD), x=62, z=298, ry=22))
        parts.append(s3d.at(s3d.material(s3d.box("arms_raised", 160, 24, 24), *GOLD), z=360))
        parts.append(s3d.at(s3d.material(s3d.sphere("star_held", 48), *GOLD), z=384))
    return s3d.assembly("ev_award_statuette_winged_gold_statuette", *parts)
