"""Compact back-alley garage 2-light red/green signal post (360x360x2600mm)."""
import sand3d as s3d

HEAD = ("painted_metal", "#3A4048")
POLE = ("steel", "#6C757D")
TRIM = ("painted_metal", "#F4B400")
RED = ("light", "#FF2A2A")
AMBER = ("light", "#FFAA00")
GREEN = ("light", "#18E860")
WHITE = ("light", "#F0F8FF")
CONCRETE = ("concrete", "#9AA0A6")


def build():
    parts = []
    # Compact 2-aspect red/green garage alley signal
    parts.append(s3d.material(s3d.box("base_1", 320, 320, 120), *CONCRETE))
    parts.append(s3d.at(s3d.material(s3d.cylinder("pole_2", 96, 1860), *POLE), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("head_3", 280, 240, 620), *HEAD), z=1980))
    parts.append(s3d.at(s3d.material(s3d.cylinder("red_4", 180, 36), *RED), y=-124, z=2430, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("grn_5", 180, 36), *GREEN), y=-124, z=2140, rx=90))
    return s3d.assembly("traffic_signal_alley_oneway", *parts)
