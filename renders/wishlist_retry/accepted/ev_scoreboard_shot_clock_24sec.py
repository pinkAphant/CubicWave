"""Stylized low-poly 24-second basketball shot clock with red 7-segment display."""
import sand3d as s3d

METAL = ("painted_metal", "#1C1E22")
RED_LED = ("light", "#FF3228")
YELLOW = ("painted_metal", "#F2C424")
STEEL = ("steel", "#3A4048")

WIDTH = 780
DEPTH = 420
HEIGHT = 1180


def build():
    parts = []
    # Pedestal base seated at z=0
    base_plate = s3d.at(s3d.material(s3d.box("shot_clock_base", 420, 360, 48), *METAL), z=0)
    pedestal = s3d.at(s3d.material(s3d.box("shot_clock_pedestal", 140, 140, 420), *STEEL), z=48)
    parts.extend([base_plate, pedestal])

    # Main scoreboard housing (780 x 260 x 620)
    housing = s3d.at(s3d.material(s3d.box("shot_clock_housing", WIDTH, 260, 620), *METAL), z=468)
    parts.append(housing)

    # Yellow horn rim on top
    horn_rim = s3d.at(s3d.material(s3d.box("horn_rim", WIDTH + 20, 280, 44), *YELLOW), z=1088)
    parts.append(horn_rim)

    # Front red 7-segment display window (780 x 24 x 340)
    display_win = s3d.at(s3d.material(s3d.box("shot_clock_display", 680, 24, 340), *RED_LED), y=-134, z=608)
    parts.append(display_win)

    return s3d.assembly("ev_scoreboard_shot_clock_24sec", *parts)
