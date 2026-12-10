"""Charred yakisugi and shoji corner shopfront with glazed display and striped canopy."""
import sand3d as s3d

WIDTH = 2400
DEPTH = 2200
HEIGHT = 2400
CEDAR = ("walnut", "#262528")
SHOJI = ("light", "#f2ead8")
GLASS = ("glass", "#91b8c4")
FRAME = ("oak", "#5b3b24")
CANOPY_A = ("fabric", "#b83b32")
CANOPY_B = ("fabric", "#e8dcc0")
LAMP = ("light", "#ffd27a")

PIECE_META = {"colliderMode": "box", "mass_kg": {"shopfront": 180.0}}


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("shopfront_floor", WIDTH, DEPTH, 100), *FRAME), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("shopfront_back_wall", WIDTH, 100, HEIGHT - 100), *CEDAR), y=1050, z=100))
    parts.append(s3d.at(s3d.material(s3d.box("shopfront_left_pier", 180, 100, HEIGHT - 100), *CEDAR), x=-1110, y=-1050, z=100))
    parts.append(s3d.at(s3d.material(s3d.box("shopfront_right_pier", 180, 100, HEIGHT - 100), *CEDAR), x=1110, y=-1050, z=100))
    parts.append(s3d.at(s3d.material(s3d.box("shopfront_lintel", WIDTH, 100, 300), *CEDAR), y=-1050, z=2100))
    parts.append(s3d.at(s3d.material(s3d.box("shopfront_display_sill", 1400, 100, 500), *CEDAR), x=-300, y=-1050, z=100))
    parts.append(s3d.at(s3d.material(s3d.box("shopfront_display_glass", 1400, 20, 1500), *GLASS), x=-300, y=-1050, z=600))
    parts.append(s3d.at(s3d.material(s3d.box("shopfront_display_mullion", 60, 100, 1500), *FRAME), x=-300, y=-1050, z=600))
    parts.append(s3d.at(s3d.material(s3d.box("shopfront_side_door", 700, 60, 1900), *SHOJI), x=700, y=-1050, z=100))
    parts.append(s3d.at(s3d.material(s3d.box("shopfront_door_frame", 760, 100, 1960), *FRAME), x=700, y=-1050, z=100))
    parts.append(s3d.at(s3d.material(s3d.box("shopfront_canopy", WIDTH, 500, 80), *CANOPY_A), y=-1250, z=1900))
    parts.append(s3d.at(s3d.material(s3d.box("shopfront_canopy_stripe", 300, 500, 80), *CANOPY_B), x=-600, y=-1250, z=1900))
    parts.append(s3d.at(s3d.material(s3d.box("shopfront_canopy_stripe_2", 300, 500, 80), *CANOPY_B), x=600, y=-1250, z=1900))
    parts.append(s3d.at(s3d.material(s3d.box("shopfront_lantern", 200, 200, 300), *LAMP), x=-900, y=-1150, z=1700))
    return s3d.assembly("shenmue_machiya_corner_shopfront", *parts)
