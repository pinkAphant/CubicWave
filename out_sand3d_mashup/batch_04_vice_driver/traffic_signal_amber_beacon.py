"""Flashing amber beach-zone school crosswalk beacon post (440x440x3200mm)."""
import sand3d as s3d

HEAD = ("painted_metal", "#F4B400")
POLE = ("steel", "#5C646C")
TRIM = ("painted_metal", "#22262C")
RED = ("light", "#FF2A2A")
AMBER = ("light", "#FFAA00")
GREEN = ("light", "#18E860")
WHITE = ("light", "#F0F8FF")
CONCRETE = ("concrete", "#9AA0A6")


def build():
    parts = []
    # Flashing amber crosswalk beacon post with diamond warning sign
    parts.append(s3d.material(s3d.cylinder("base_1", 320, 140), *CONCRETE))
    parts.append(s3d.at(s3d.material(s3d.cylinder("pole_2", 110, 2900), *POLE), z=140))
    parts.append(s3d.at(s3d.material(s3d.box("sign_3", 620, 24, 620), *HEAD), y=-70, z=1800, ry=45))
    parts.append(s3d.at(s3d.material(s3d.box("beacon_box_4", 320, 260, 360), *HEAD), z=2800))
    parts.append(s3d.at(s3d.material(s3d.cylinder("amber_lens_5", 210, 40), *AMBER), y=-136, z=2980, rx=90))
    return s3d.assembly("traffic_signal_amber_beacon", *parts)
