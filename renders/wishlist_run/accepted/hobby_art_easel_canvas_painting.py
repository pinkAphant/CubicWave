"""A-frame beechwood artist easel holding a stretched canvas painting (640x580x1620 mm)."""
import sand3d as s3d

BEECH = ("oak", "#C6935A")
CANVAS = ("fabric", "#F6F2E8")
PALETTE = ("oak", "#9C6B3B")
RED = ("painted_metal", "#C8382B")
BLUE = ("painted_metal", "#2B5FC8")
YELLOW = ("painted_metal", "#E8B828")


def build():
    parts = []
    # Front tripod legs (splayed in X)
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"front_leg_{sx}", 42, 42, 1580), *BEECH), x=sx * 260, y=-180, z=0, ry=-sx * 8))
    # Rear tripod leg (splayed in Y)
    parts.append(s3d.at(s3d.material(s3d.box("rear_leg", 42, 42, 1580), *BEECH), x=0, y=220, z=0, rx=12))
    # Crossbar tie
    parts.append(s3d.at(s3d.material(s3d.box("cross_tie", 480, 32, 32), *BEECH), x=0, y=120, z=520))
    # Adjustable canvas tray ledge
    parts.append(s3d.at(s3d.material(s3d.box("canvas_tray", 560, 64, 36), *BEECH), x=0, y=-140, z=560))
    # Stretched canvas painting
    parts.append(s3d.at(s3d.material(s3d.box("canvas_board", 520, 24, 640), *CANVAS), x=0, y=-120, z=596))
    # Colorful abstract blocks on canvas
    parts.append(s3d.at(s3d.material(s3d.box("abs_red", 180, 12, 220), *RED), x=-110, y=-134, z=720))
    parts.append(s3d.at(s3d.material(s3d.box("abs_blue", 160, 12, 180), *BLUE), x=100, y=-134, z=860))
    parts.append(s3d.at(s3d.material(s3d.box("abs_yellow", 240, 12, 120), *YELLOW), x=0, y=-134, z=640))
    # Resting artist palette on tray
    parts.append(s3d.at(s3d.material(s3d.box("artist_palette", 260, 160, 18), *PALETTE), x=140, y=-140, z=596))
    return s3d.assembly("hobby_art_easel_canvas_painting", *parts)
