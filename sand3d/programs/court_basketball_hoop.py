"""Measured metric basketball hoop: 3050 mm rim, 450 mm clear inner diameter.

Local Z=0 is the playing/mount surface. The backboard is 1800 x 1050 mm,
bottom Z=2900. The torus centerline is Z=3050 and its center is 375 mm in
front of the board face, leaving the regulation-inspired 150 mm board-to-rim
offset. Net strands are visual-only; all remaining collision is trimesh, never
an invisible whole-hoop box across the play area.
"""
import math

import sand3d as s3d
from court_kit import STEEL, ORANGE, WHITE, DARK, GLASS, court_meta, at_box

RIM_CENTER_HEIGHT = 3050
RIM_INNER_DIAMETER = 450
RIM_WIRE = 20
RIM_CENTERLINE_DIAMETER = RIM_INNER_DIAMETER + RIM_WIRE
BACKBOARD_WIDTH = 1800
BACKBOARD_HEIGHT = 1050
BACKBOARD_BOTTOM = 2900
BOARD_FRONT_Y = -25
RIM_CENTER_Y = -400

PIECE_META = court_meta(
    "court_basketball_hoop", "metric", "court.hoop_anchor_pattern",
    rimCenterHeightMm=RIM_CENTER_HEIGHT,
    rimInnerDiameterMm=RIM_INNER_DIAMETER,
    backboardWidthMm=BACKBOARD_WIDTH,
    backboardHeightMm=BACKBOARD_HEIGHT,
    backboardBottomMm=BACKBOARD_BOTTOM,
    boardFrontToRimCenterMm=375,
    underHoopCollision="trimesh support/rim only; net excluded; no aggregate bounding box",
)
PIECE_META["colliderMode"] = "trimesh"
PIECE_META["no_collider"] = [f"net_strand_{i}" for i in range(12)] + [
    "net_lower_ring", "target_top", "target_bottom", "target_left", "target_right",
]


def build():
    parts = [
        s3d.material(at_box("hoop_base", 1000, 1200, 100, y=350), *STEEL),
        s3d.material(at_box("hoop_mast", 160, 160, 3300, y=650, z=100), *STEEL),
        s3d.material(at_box("hoop_board_arm", 140, 700, 140, y=325, z=3300), *STEEL),
        s3d.material(at_box("backboard", BACKBOARD_WIDTH, 50, BACKBOARD_HEIGHT, z=BACKBOARD_BOTTOM), *GLASS),
        s3d.material(at_box("backboard_frame", BACKBOARD_WIDTH + 80, 70, 60, z=BACKBOARD_BOTTOM - 30), *WHITE),
        s3d.material(at_box("rim_board_bracket", 100, 375, 80, y=-212.5, z=3000), *ORANGE),
    ]
    rim = s3d.at(s3d.torus("basketball_rim", RIM_CENTERLINE_DIAMETER, RIM_WIRE),
                 y=RIM_CENTER_Y, z=RIM_CENTER_HEIGHT - RIM_WIRE / 2)
    parts.append(s3d.material(rim, *ORANGE))
    target = [
        at_box("target_top", 590, 12, 45, y=-32, z=3290),
        at_box("target_bottom", 590, 12, 45, y=-32, z=2900),
        at_box("target_left", 45, 12, 450, x=-272.5, y=-32, z=2900),
        at_box("target_right", 45, 12, 450, x=272.5, y=-32, z=2900),
    ]
    parts.append(s3d.material(s3d.group("backboard_target", *target), *WHITE))
    for i in range(12):
        angle = 2 * math.pi * i / 12
        x = 190 * math.cos(angle)
        y = RIM_CENTER_Y + 190 * math.sin(angle)
        strand = s3d.at(s3d.cylinder(f"net_strand_{i}", 8, 280), x=x, y=y, z=2750)
        parts.append(s3d.material(strand, *WHITE))
    lower = s3d.at(s3d.torus("net_lower_ring", 340, 8), y=RIM_CENTER_Y, z=2740)
    parts.append(s3d.material(lower, *WHITE))
    return s3d.assembly("court_basketball_hoop", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/court_basketball_hoop.glb")
