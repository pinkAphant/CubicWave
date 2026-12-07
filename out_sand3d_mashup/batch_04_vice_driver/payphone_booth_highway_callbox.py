"""Vandal-resistant yellow steel highway emergency callbox post (460x380x2180mm)."""
import sand3d as s3d

FRAME = ("painted_metal", "#F4B400")
ACCENT = ("painted_metal", "#22262C")
LIGHT = ("light", "#FF3B30")
GLASS = ("glass", "#D8EEF5")
STEEL = ("steel", "#262A30")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    # Highway emergency steel callbox post with solar/strobe cap
    parts.append(s3d.material(s3d.box("foot_1", 360, 360, 80), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.cylinder("pole_2", 100, 1980), *STEEL), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("box_shell_3", 380, 260, 540), *FRAME), y=-40, z=1180))
    parts.append(s3d.at(s3d.material(s3d.box("door_flap_4", 320, 24, 460), *ACCENT), y=-174, z=1220))
    parts.append(s3d.at(s3d.material(s3d.cylinder("strobe_5", 140, 140), *LIGHT), z=2060))
    return s3d.assembly("payphone_booth_highway_callbox", *parts)
