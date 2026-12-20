"""Pocket-sized desktop microcassette dictaphone transcriber."""
import sand3d as s3d

PLASTIC = ("plastic", "#383C42")
GLASS = ("glass", "#CDE4EA")
CHROME = ("chrome", "#CFD6DC")
RUBBER = ("rubber", "#222426")


def build():
    parts = []
    # Sloped console base (175 x 220 x 75)
    parts.append(s3d.at(s3d.material(s3d.box("console_base", 175, 220, 36), *PLASTIC), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("console_top", 175, 220, 39), *PLASTIC), z=36))

    # Clear glass tape door
    parts.append(s3d.at(s3d.material(s3d.box("tape_door", 110, 120, 10), *GLASS), x=-12, y=-24, z=75))

    # Chrome speed sliders & transport buttons
    for i in range(3):
        parts.append(s3d.at(s3d.material(s3d.box(f"speed_slider_{i}", 14, 24, 10), *CHROME), x=56, y=-40 + i * 34, z=75))

    # Coiled rubber foot-pedal plug
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("foot_pedal", 44, 18), *RUBBER), x=0, y=130, z=0))
        parts.append(s3d.at(s3d.material(s3d.torus("cord_coil", 56, 10), *RUBBER), x=0, y=130, z=18))

    return s3d.assembly("retro_dictaphone_microcassette", *parts)
