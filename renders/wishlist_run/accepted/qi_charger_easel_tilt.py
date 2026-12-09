"""Tilted Qi wireless phone charging easel stand with rear kick-leg."""
import sand3d as s3d

PLASTIC = ("plastic", "#2A2D34")
FABRIC = ("fabric", "#4A505C")
STEEL = ("brushed_steel", "#8F96A0")

WIDTH = 78
DEPTH = 92
HEIGHT = 118


def build():
    parts = []
    # Weighted plastic foot seated at z=0
    foot = s3d.at(s3d.material(s3d.box("weighted_foot", WIDTH, DEPTH, 14), *PLASTIC), x=0, y=0, z=0)
    parts.append(foot)

    # 65-degree angled fabric induction cradle (top at z=118)
    cradle = s3d.at(
        s3d.material(s3d.box("induction_cradle", 72, 14, 108), *FABRIC),
        x=0,
        y=14,
        z=10,
        rx=-25,
    )
    # Bottom lip shelf
    lip = s3d.at(
        s3d.material(s3d.box("bottom_lip_shelf", 72, 24, 10), *PLASTIC),
        x=0,
        y=-14,
        z=14,
    )
    # Brushed steel rear kick-leg
    kickleg = s3d.at(
        s3d.material(s3d.box("rear_kick_leg", 24, 12, 96), *STEEL),
        x=0,
        y=32,
        z=14,
        rx=22,
    )
    parts.extend([cradle, lip, kickleg])

    return s3d.assembly("qi_charger_easel_tilt", *parts)
