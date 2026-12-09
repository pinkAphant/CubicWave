"""Club bar counter with frosted glowing front panel and marble top."""
import sand3d as s3d

METAL = ("painted_metal", "#22252A")
FROST = ("glass", "#D8EEF4")
GLOW = ("light", "#48E8FF")
MARBLE = ("marble", "#EAE6DE")


def build():
    parts = []
    # Base plinth seated at z=0
    plinth = s3d.at(s3d.material(s3d.box("counter_plinth", 1800, 560, 80), *METAL), y=40, z=0)
    parts.append(plinth)

    # Main counter body
    body = s3d.at(s3d.material(s3d.box("counter_body", 1800, 520, 920), *METAL), y=60, z=80)
    parts.append(body)

    # Frosted glass front panel + glowing cyan light strip
    frost_panel = s3d.at(s3d.material(s3d.box("frosted_front_panel", 1720, 24, 760), *FROST), y=-208, z=120)
    glow_strip = s3d.at(s3d.material(s3d.box("cyan_glow_strip", 1740, 16, 48), *GLOW), y=-216, z=860)
    parts.extend([frost_panel, glow_strip])

    # Marble counter top (1840 x 680 x 80 at z=1000)
    top = s3d.at(s3d.material(s3d.box("marble_counter_top", 1840, 680, 80), *MARBLE), y=0, z=1000)
    parts.append(top)

    return s3d.assembly("bar_counter_backlit_acrylic", *parts)
