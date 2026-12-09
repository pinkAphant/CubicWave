"""Translucent teal 1990s pocket pager beeper with LCD, buttons, and belt clip."""
import sand3d as s3d

WIDTH = 68
DEPTH = 28
HEIGHT = 48

TEAL = ("plastic", "#2C8C96")
LCD = ("light", "#8EA882")
RUBBER = ("rubber", "#222528")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    parts = []
    # Main pager body (68 x 22 x 48)
    body = s3d.at(s3d.material(s3d.box("pager_body", WIDTH, 22, HEIGHT), *TEAL), y=3, z=0)
    parts.append(body)

    # Top 2-line LCD screen (recessed 1 mm into front face)
    lcd = s3d.at(s3d.material(s3d.box("lcd_screen", 52, 12, 16), *LCD), y=-3, z=26)
    parts.append(lcd)

    # Three rubber buttons along bottom front
    for i, bx in enumerate((-18, 0, 18)):
        btn = s3d.at(
            s3d.material(s3d.box(f"pager_button_{i}", 12, 10, 10), *RUBBER),
            x=bx,
            y=-8,
            z=6,
        )
        parts.append(btn)

    # Spring steel belt clip on back (y = 14..28 -> total Y = 28 mm)
    clip_arm = s3d.at(s3d.material(s3d.box("belt_clip_arm", 14, 6, 36), *STEEL), y=17, z=8)
    clip_hook = s3d.at(s3d.material(s3d.box("belt_clip_hook", 14, 8, 8), *STEEL), y=24, z=8)
    parts.extend([clip_arm, clip_hook])

    return s3d.assembly("pager_beeper_belt_clip", *parts)
