"""Pair of retro late-90s beige 2.0 desktop computer speakers."""
import sand3d as s3d

BEIGE = ("plastic", "#DCD5C4")
CHARCOAL = ("fabric", "#3A3E45")
CHROME = ("chrome", "#C6CCD3")
GREEN = ("light", "#35DF6A")
CABLE = ("rubber", "#24272B")


def build():
    parts = []

    # Connecting rear audio cable above z=0 so both speakers form one connected assembly
    cable = s3d.at(
        s3d.material(s3d.box("speaker_link_cable", 190, 12, 10), *CABLE),
        x=0,
        y=50,
        z=14,
    )
    parts.append(cable)

    for side, sx in (("left", -90), ("right", 90)):
        s_bot = s3d.at(s3d.rect(100, 112), x=sx, y=4, z=0)
        s_top = s3d.at(s3d.rect(100, 100), x=sx, y=10, z=194)
        cab = s3d.material(s3d.loft(f"speaker_cabinet_{side}", s_bot, s_top), *BEIGE)

        grille = s3d.at(
            s3d.material(s3d.box(f"speaker_grille_{side}", 82, 12, 124), *CHARCOAL),
            x=sx,
            y=-54,
            z=54,
            rx=-4,
        )
        parts.extend([cab, grille])

        if side == "right":
            with s3d.facets(8):
                knob = s3d.at(
                    s3d.material(s3d.cylinder("volume_dial_knob", 22, 14), *CHROME),
                    x=sx - 18,
                    y=-48,
                    z=26,
                    rx=90,
                )
                parts.append(knob)
            led = s3d.at(
                s3d.material(s3d.box("power_led", 10, 12, 10), *GREEN),
                x=sx + 22,
                y=-56,
                z=22,
            )
            parts.append(led)

    return s3d.assembly("tech_desktop_speakers_pair", *parts)
