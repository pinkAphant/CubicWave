"""Integrated concrete-and-steel transit plaza phone pillar (640x640x2200mm)."""
import sand3d as s3d

FRAME = ("painted_metal", "#8D949B")
ACCENT = ("painted_metal", "#264653")
LIGHT = ("light", "#F4A261")
GLASS = ("glass", "#D8EEF5")
STEEL = ("steel", "#262A30")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    # Square urban transit phone pillar with recessed alcove
    parts.append(s3d.material(s3d.box("pillar_low_1", 640, 640, 1060), *FRAME))
    parts.append(s3d.at(s3d.material(s3d.box("pillar_back_2", 640, 320, 960), *FRAME), y=160, z=1060))
    parts.append(s3d.at(s3d.material(s3d.box("pillar_top_3", 640, 640, 180), *ACCENT), z=2020))
    parts.append(s3d.at(s3d.material(s3d.box("beacon_band_4", 660, 660, 70), *LIGHT), z=2080))
    parts.append(s3d.at(s3d.material(s3d.box("phone_box_5", 240, 150, 480), *STEEL), y=-60, z=1160))
    parts.append(s3d.at(s3d.material(s3d.box("keypad_6", 140, 24, 140), *CHROME), y=-138, z=1400))
    parts.append(s3d.at(s3d.material(s3d.box("coin_ret_7", 90, 24, 90), *CHROME), y=-138, z=1230))
    parts.append(s3d.at(s3d.material(s3d.box("handset_8", 56, 60, 210), *STEEL), x=-95, y=-138, z=1370))
    return s3d.assembly("payphone_booth_bus_pillar", *parts)
