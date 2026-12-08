"""Traditional brass glass-paneled carriage alarm clock with Roman dial."""
import sand3d as s3d

BRASS = ("brass", "#D6AE48")
GLASS = ("glass", "#E8F4FA")
DIAL = ("ceramic", "#F4EFE2")
IRON = ("steel", "#2A2E34")


def build():
    parts = []
    # Four corner brass pillars (92 x 68 x 112)
    for px in (-40, 40):
        for py in (-28, 28):
            parts.append(s3d.at(s3d.material(s3d.box(f"pillar_{px}_{py}", 12, 12, 112), *BRASS), x=px, y=py, z=0))

    # Top and bottom brass frames
    parts.append(s3d.at(s3d.material(s3d.box("base_frame", 92, 68, 10), *BRASS), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("top_frame", 92, 68, 10), *BRASS), z=102))

    # Clear glass side windows
    parts.append(s3d.at(s3d.material(s3d.box("glass_left", 4, 44, 92), *GLASS), x=-40, z=10))
    parts.append(s3d.at(s3d.material(s3d.box("glass_right", 4, 44, 92), *GLASS), x=40, z=10))
    parts.append(s3d.at(s3d.material(s3d.box("glass_back", 68, 4, 92), *GLASS), y=28, z=10))

    # Top swing bail handle (z = 112..136)
    parts.append(s3d.at(s3d.material(s3d.box("bail_handle", 68, 8, 24), *BRASS), z=112))

    # Ceramic Roman dial face + brass hands
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("roman_dial", 56, 8), *DIAL), y=-18, z=56, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("hour_hand", 4, 4, 18), *IRON), y=-26, z=56))
    parts.append(s3d.at(s3d.material(s3d.box("minute_hand", 22, 4, 4), *IRON), x=8, y=-26, z=56))

    return s3d.assembly("carriage_clock_brass", *parts)
