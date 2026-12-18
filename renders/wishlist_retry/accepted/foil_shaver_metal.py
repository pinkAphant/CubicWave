"""Barber-style double-foil electric shaver standing upright."""
import sand3d as s3d

STEEL = ("brushed_steel", "#B8C0C8")
BRASS = ("brass", "#D6B04A")
DARK = ("plastic", "#22252A")


def build():
    parts = []
    # Brushed steel shaver body seated at z=0
    body = s3d.at(s3d.material(s3d.box("shaver_body", 62, 36, 96), *STEEL), z=0)
    parts.append(body)

    # Front power toggle
    toggle = s3d.at(s3d.material(s3d.box("power_toggle", 14, 10, 16), *DARK), y=-18, z=44)
    parts.append(toggle)

    # Brass dual micro-foil cutter head
    head = s3d.at(s3d.material(s3d.box("cutter_head", 62, 36, 28), *BRASS), z=96)
    parts.append(head)

    return s3d.assembly("foil_shaver_metal", *parts)
