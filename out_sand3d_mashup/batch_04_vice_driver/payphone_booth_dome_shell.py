"""Curved acrylic dome acoustic payphone booth on steel post (780x640x2140mm)."""
import sand3d as s3d

FRAME = ("painted_metal", "#2B3A67")
ACCENT = ("painted_metal", "#E84A5F")
LIGHT = ("light", "#00E5FF")
GLASS = ("glass", "#D8EEF5")
STEEL = ("steel", "#262A30")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    # Curved acrylic dome acoustic shell on steel pedestal
    parts.append(s3d.material(s3d.cylinder("base_1", 420, 50), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.cylinder("post_2", 110, 1340), *FRAME), z=50))
    parts.append(s3d.at(s3d.material(s3d.dome("shell_top_3", 780, 420), *GLASS), z=1720))
    parts.append(s3d.at(s3d.material(s3d.box("shell_back_4", 680, 40, 560), *FRAME), y=240, z=1260))
    parts.append(s3d.at(s3d.material(s3d.box("ring_trim_5", 780, 640, 60), *ACCENT), z=1680))
    parts.append(s3d.at(s3d.material(s3d.box("phone_box_6", 240, 150, 480), *STEEL), y=150, z=1300))
    parts.append(s3d.at(s3d.material(s3d.box("keypad_7", 140, 24, 140), *CHROME), y=72, z=1540))
    parts.append(s3d.at(s3d.material(s3d.box("coin_ret_8", 90, 24, 90), *CHROME), y=72, z=1370))
    parts.append(s3d.at(s3d.material(s3d.box("handset_9", 56, 60, 210), *STEEL), x=-95, y=72, z=1510))
    return s3d.assembly("payphone_booth_dome_shell", *parts)
