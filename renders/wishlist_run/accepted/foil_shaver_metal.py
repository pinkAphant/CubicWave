"""Barber-style double-foil electric shaver standing upright."""
import sand3d as s3d

STEEL = ("brushed_steel", "#B8C0C8")
BRASS = ("brass", "#D6B04A")
DARK = ("plastic", "#22252A")


def build():
    parts = []
    # Brushed steel body seated at z=0
    body = s3d.at(s3d.material(s3d.box("shaver_body", 62, 36, 96), *STEEL), z=0)
    parts.append(body)

    # Front power toggle
    toggle = s3d.at(s3d.material(s3d.box("power_toggle", 16, 10, 14), *DARK), y=-20, z=68)
    parts.append(toggle)

    # Brass dual micro-foil cutter head
    head = s3d.at(s3d.material(s3d.box("foil_head", 58, 28, 28), *BRASS), z=96)
    parts.append(head)

    # Twin foil cutter bars
    for i, fx in enumerate((-14, 14)):
        foil = s3d.at(s3d.material(s3d.box(f"foil_bar_{i}", 22, 22, 10), *STEEL), x=fx, z=114)
        parts.append(foil)

    return s3d.assembly("foil_shaver_metal", *parts)
