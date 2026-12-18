"""Motorsports pit-lane digital lap tower with 4-sided LED position readouts."""
import sand3d as s3d

STEEL = ("steel", "#24282E")
DARK = ("painted_metal", "#16191E")
AMBER = ("light", "#FFAA20")


def build():
    parts = []
    # Base plinth (680 x 680 x 160 mm at z=0)
    parts.append(s3d.at(s3d.material(s3d.box("scoreboard_plinth", 680, 680, 160), *STEEL), z=0))

    # Central pylon column (z=160..2200)
    parts.append(s3d.at(s3d.material(s3d.box("scoreboard_pylon", 220, 220, 2040), *STEEL), z=160))

    # 4-sided LED readout head (z=2200..2650)
    parts.append(s3d.at(s3d.material(s3d.box("scoreboard_head_core", 620, 620, 450), *DARK), z=2200))
    for name, w, d, x, y in [
        ("scoreboard_led_n", 560, 24, 0, 316),
        ("scoreboard_led_s", 560, 24, 0, -316),
        ("scoreboard_led_e", 24, 560, 316, 0),
        ("scoreboard_led_w", 24, 560, -316, 0),
    ]:
        parts.append(s3d.at(s3d.material(s3d.box(name, w, d, 320), *AMBER), x=x, y=y, z=2265))

    return s3d.assembly("ev_scoreboard_digital_lap_tower", *parts)
