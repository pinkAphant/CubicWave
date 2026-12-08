"""Compact Japanese fuzzy-logic countertop rice cooker with LCD clock."""
import sand3d as s3d

PLASTIC = ("plastic", "#F4F4F0")
STEEL = ("brushed_steel", "#C8D0D8")
LCD = ("light", "#38E89E")
DARK = ("plastic", "#2A2E34")


def build():
    parts = []
    with s3d.facets(12):
        # Rounded plastic body (280 x 280 x 170)
        body = s3d.at(
            s3d.material(s3d.cylinder("cooker_body", 280, 170), *PLASTIC),
            z=0,
        )
        # Brushed steel lid dome + accent rim (z = 170..240)
        lid_rim = s3d.at(
            s3d.material(s3d.cylinder("lid_accent_rim", 284, 16), *STEEL),
            z=170,
        )
        lid_dome = s3d.at(
            s3d.material(s3d.cylinder("lid_dome", 260, 54), *PLASTIC),
            z=186,
        )
        # Steam vent on top
        vent = s3d.at(
            s3d.material(s3d.box("steam_vent", 48, 24, 14), *DARK),
            x=60,
            y=40,
            z=226,
        )
        parts.extend([body, lid_rim, lid_dome, vent])

    # Front control panel + glowing LCD clock display
    panel = s3d.at(
        s3d.material(s3d.box("control_panel", 140, 16, 64), *DARK),
        y=-136,
        z=60,
    )
    lcd = s3d.at(
        s3d.material(s3d.box("lcd_clock_display", 96, 12, 32), *LCD),
        y=-142,
        z=76,
    )
    parts.extend([panel, lcd])

    return s3d.assembly("food_rice_cooker_digital", *parts)
