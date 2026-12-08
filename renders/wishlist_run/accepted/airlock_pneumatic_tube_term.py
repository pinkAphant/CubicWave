"""Retro-futuristic pneumatic message-tube terminal station."""
import sand3d as s3d

COPPER = ("copper", "#C67B48")
BLUE = ("painted_metal", "#5C7888")
GLASS = ("glass", "#CDE4EA")
BRASS = ("brass", "#C49A42")


def build():
    parts = []
    # Base flange seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("base_flange", 480, 380, 40), *BLUE), z=0))
    # Curved copper vertical dispatch pipe (1680 mm tall)
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("dispatch_pipe", 120, 1640), *COPPER), x=-120, z=40))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pipe_elbow", 120, 220), *COPPER), x=-120, z=1560, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("catch_basket", 220, 260), *BLUE), x=120, z=1420))
        parts.append(s3d.at(s3d.material(s3d.cylinder("capsule_window", 160, 140), *GLASS), x=120, z=1480))
        parts.append(s3d.at(s3d.material(s3d.cylinder("air_valve", 80, 100), *BRASS), x=-120, y=-100, z=900, rx=90))
    return s3d.assembly("airlock_pneumatic_tube_term", *parts)
