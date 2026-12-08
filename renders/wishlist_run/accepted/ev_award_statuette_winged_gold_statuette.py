"""Stylized low-poly winged gold award statuette seated at z=0 (240x240x480 mm)."""
import sand3d as s3d

MARBLE = ("marble", "#222428")
GOLD = ("brass", "#e8c038")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("marble_pedestal", 240, 120), *MARBLE))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_cap", 200, 24), *MARBLE), z=120))
    # Stylized faceted winged figure holding a star
    parts.append(s3d.at(s3d.material(s3d.box("figure_robe", 110, 90, 150), *GOLD), z=144))
    parts.append(s3d.at(s3d.material(s3d.box("figure_chest", 84, 68, 70), *GOLD), z=294))
    parts.append(s3d.at(s3d.material(s3d.box("figure_head", 56, 56, 56), *GOLD), z=364))
    parts.append(s3d.at(s3d.material(s3d.box("wing_left", 24, 120, 150), *GOLD), x=-76, y=20, z=280, rx=12))
    parts.append(s3d.at(s3d.material(s3d.box("wing_right", 24, 120, 150), *GOLD), x=76, y=20, z=280, rx=12))
    parts.append(s3d.at(s3d.material(s3d.box("star_held", 60, 20, 60), *GOLD), y=-70, z=300))
    return s3d.assembly("ev_award_statuette_winged_gold_statuette", *parts)
