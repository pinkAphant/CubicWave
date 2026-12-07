"""Retro 1980s bedside LED digital clock radio with walnut sleeve and red 7-segment display."""
import sand3d as s3d

WALNUT = ("walnut", "#6D4729")
BLACK_PLASTIC = ("plastic", "#23262A")
GLASS_DARK = ("glass", "#1A1D22")
LED_RED = ("light", "#FF3329")
SILVER = ("brushed_steel", "#CFD4DA")


def build():
    parts = []
    # Open walnut sleeve (168 x 104 x 70 at z = 0..70) built from bottom, top, left, right slabs
    parts.append(s3d.at(s3d.material(s3d.box("sleeve_bottom", 168, 104, 12), *WALNUT), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("sleeve_top", 168, 104, 12), *WALNUT), z=58))
    parts.append(s3d.at(s3d.material(s3d.box("sleeve_left", 12, 98, 46), *WALNUT), x=-78, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("sleeve_right", 12, 98, 46), *WALNUT), x=78, z=12))

    # Matte-black rear & front face core
    parts.append(s3d.at(s3d.material(s3d.box("clock_core", 144, 88, 46), *BLACK_PLASTIC), y=4, z=12))

    # Dark glass display window on front face
    parts.append(s3d.at(s3d.material(s3d.box("display_glass", 124, 12, 36), *GLASS_DARK), y=-42, z=17))

    # Glowing red LED 7-segment digit bars
    for i, dx in enumerate((-42, -16, 16, 42), 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"digit_bar_{i}", 12, 10, 22), *LED_RED), x=dx, y=-45, z=24))

    # Wide silver top snooze bar (z = 66..76)
    parts.append(s3d.at(s3d.material(s3d.box("snooze_bar", 96, 28, 10), *SILVER), y=-10, z=66))

    return s3d.assembly("tech_alarm_clock_digital", *parts)
