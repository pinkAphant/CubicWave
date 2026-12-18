"""Clip-on digital step pedometer with recessed LCD and rear spring belt clip."""
import sand3d as s3d

BLUE = ("plastic", "#3888C8")
LCD = ("light", "#9AB48C")
ORANGE = ("plastic", "#E86A28")
DARK = ("plastic", "#22262C")

WIDTH = 54
DEPTH = 24
HEIGHT = 48


def build():
    parts = []
    # Main pedometer body (54 x 16 x 48 at y=+4)
    body = s3d.at(
        s3d.material(s3d.box("pedometer_body", WIDTH, 16, HEIGHT), *BLUE),
        y=4,
        z=0,
    )
    parts.append(body)

    # Recessed LCD screen (54 x 10 x 22 at y=-12, z=16)
    lcd = s3d.at(
        s3d.material(s3d.box("lcd_screen", WIDTH, 10, 22), *LCD),
        y=-12,
        z=16,
    )
    # Orange reset button (14 x 10 x 10 at y=-12, z=2)
    btn = s3d.at(
        s3d.material(s3d.box("reset_button", 14, 10, 10), *ORANGE),
        y=-12,
        z=2,
    )
    # Rear spring belt clip (20 x 8 x 40 at y=-8, z=8)
    clip = s3d.at(
        s3d.material(s3d.box("belt_clip", 20, 8, 40), *DARK),
        y=-8,
        z=8,
    )
    parts.extend([lcd, btn, clip])

    return s3d.assembly("pedometer_clip_lcd", *parts)
