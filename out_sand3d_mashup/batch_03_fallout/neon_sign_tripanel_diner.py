"""Tri-panel staggered roadside diner neon pylon sign (1740x680x3700mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#B82A2A")
NEON1 = ("light", "#4CE8FF")
NEON2 = ("light", "#FFE468")
CONCRETE = ("concrete", "#787A74")
STEEL = ("steel", "#2E3238")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("footing", 1740, 680, 320), *CONCRETE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("pylon_spine", 540, 420, 3380), *BODY), z=320))
    parts.append(s3d.at(s3d.material(s3d.box("panel_1", 1620, 280, 540), *BODY), z=1200))
    parts.append(s3d.at(s3d.material(s3d.box("neon_bar_1", 1500, 310, 220), *NEON1), z=1360))
    parts.append(s3d.at(s3d.material(s3d.box("panel_2", 1496, 280, 540), *BODY), z=2100))
    parts.append(s3d.at(s3d.material(s3d.box("neon_bar_2", 1376, 310, 220), *NEON2), z=2260))
    parts.append(s3d.at(s3d.material(s3d.box("panel_3", 1252, 280, 540), *BODY), z=2900))
    parts.append(s3d.at(s3d.material(s3d.box("neon_bar_3", 1132, 310, 220), *NEON1), z=3060))
    return s3d.assembly("neon_sign_tripanel_diner", *parts)
