"""Compact Japanese fuzzy-logic countertop rice cooker with LCD clock display."""
import sand3d as s3d

PLASTIC = ("plastic", "#F4F4F0")
STEEL = ("brushed_steel", "#C8D0D8")
LCD = ("light", "#38E89E")
DARK = ("plastic", "#2A2E34")


def build():
    parts = []
    with s3d.facets(12):
        # Main rounded plastic body (280 x 280 x 170)
        body = s3d.at(
            s3d.material(s3d.cylinder("cooker_body", 280, 170), *PLASTIC),
            z=0,
        )
        # Brushed steel lid dome & rim
        lid_rim = s3d.at(
            s3d.material(s3d.cylinder("lid_rim", 284, 24), *STEEL),
            z=170,
        )
        lid_dome = s3d.at(
            s3d.material(s3d.dome("lid_dome", 260, 46), *STEEL),
            z=194,
        )
        # Steam vent nub on top
        vent = s3d.at(
            s3d.material(s3d.box("steam_vent", 44, 24, 14), *DARK),
            y=60,
            z=226,
        )
        parts.extend([body, lid_rim, lid_dome, vent])

    # Front control panel & glowing LCD clock display
    panel = s3d.at(
        s3d.material(s3d.box("control_panel", 140, 16, 64), *DARK),
        y=-136,
        z=60,
    )
    lcd = s3d.at(
        s3d.material(s3d.box("lcd_display", 96, 10, 28), *LCD),
        y=-142,
        z=88,
    )
    parts.extend([panel, lcd])

    return s3d.assembly("food_rice_cooker_digital", *parts)
