"""Square digital magnetic kitchen timer with LCD screen and kickstand."""
import sand3d as s3d

WHITE = ("plastic", "#E8ECEF")
LCD = ("light", "#9EB492")
DARK = ("plastic", "#2A2E33")


def build():
    parts = []
    # Main white plastic body (76 x 68 x 22 at z=0)
    body = s3d.at(s3d.material(s3d.box("timer_body", 76, 68, 22), *WHITE), z=0)
    parts.append(body)

    # Recessed LCD screen on top (z=20..22)
    lcd = s3d.at(s3d.material(s3d.box("lcd_screen", 56, 42, 2), *LCD), x=0, y=4, z=20)
    parts.append(lcd)

    # Start/stop button on right side
    btn = s3d.at(s3d.material(s3d.box("start_stop_btn", 10, 16, 10), *DARK), x=33, y=-14, z=6)
    parts.append(btn)

    # Fold-out kickstand on back (y=+34)
    stand = s3d.at(s3d.material(s3d.box("kickstand", 48, 6, 14), *DARK), x=0, y=31, z=0)
    parts.append(stand)

    return s3d.assembly("kitchen_timer_digital_mag", *parts)
