"""Wasteland rail-crossing twin-signal overhead gantry (5200x1060x4600mm)."""
import sand3d as s3d

STEEL = ("painted_metal", "#52585E")
SIGN = ("painted_metal", "#C8A02C")
CONCRETE = ("concrete", "#787A74")
LIGHT = ("light", "#FF4238")
WHITE = ("painted_metal", "#E6E4DA")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("footing_mast", 900, 1060, 420), *CONCRETE), x=-2150, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("main_mast", 360, 360, 4180), *STEEL), x=-2150, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("boom_lower", 4600, 220, 180), *STEEL), x=100, z=3640))
    parts.append(s3d.at(s3d.material(s3d.box("boom_upper", 4600, 220, 180), *STEEL), x=100, z=4280))
    parts.append(s3d.at(s3d.material(s3d.box("sign_panel", 2912, 80, 1180), *SIGN), x=480, y=-140, z=3420))
    parts.append(s3d.at(s3d.material(s3d.box("sign_border", 2704, 20, 120), *WHITE), x=480, y=-186, z=4280))
    parts.append(s3d.at(s3d.material(s3d.box("beacon_lamp", 180, 120, 140), *LIGHT), x=480, y=-240, z=4440))
    return s3d.assembly("highway_gantry_rail_signal", *parts)
