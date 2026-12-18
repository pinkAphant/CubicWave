"""Translucent teal 1990s pocket pager beeper with LCD, buttons, and belt clip."""
import sand3d as s3d

TEAL = ("plastic", "#2C8C96")
LCD = ("light", "#8EA882")
RUBBER = ("rubber", "#24282A")
STEEL = ("brushed_steel", "#BCC4CA")


def build():
    parts = []
    # Main pager body (68 x 22 x 48 at y=+3)
    body = s3d.at(s3d.material(s3d.box("pager_body", 68, 22, 48), *TEAL), y=3, z=0)
    parts.append(body)

    # Top 2-line LCD screen on front face (-Y)
    lcd = s3d.at(s3d.material(s3d.box("lcd_screen", 52, 10, 20), *LCD), y=-9, z=22)
    parts.append(lcd)

    # Three rubber buttons along bottom front
    for i, bx in enumerate((-18, 0, 18)):
        btn = s3d.at(
            s3d.material(s3d.box(f"rubber_button_{i}", 12, 10, 10), *RUBBER),
            x=bx,
            y=-9,
            z=6,
        )
        parts.append(btn)

    # Spring steel belt clip on back (+Y)
    clip_arm = s3d.at(s3d.material(s3d.box("belt_clip_arm", 16, 10, 44), *STEEL), y=19, z=4)
    clip_hook = s3d.at(s3d.material(s3d.box("belt_clip_hook", 16, 10, 10), *STEEL), y=19, z=0)
    parts.extend([clip_arm, clip_hook])

    return s3d.assembly("pager_beeper_belt_clip", *parts)
