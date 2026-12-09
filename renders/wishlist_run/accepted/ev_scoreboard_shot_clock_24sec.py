"""Stylized low-poly 24-second basketball shot clock on pedestal (780x420x1180 mm)."""
import sand3d as s3d

DARK = ("painted_metal", "#1C1E22")
RED = ("light", "#FF3228")
YELLOW = ("painted_metal", "#F2C424")


def build():
    parts = []
    # Pedestal base seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_base", 420, 320, 60), *DARK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_column", 140, 140, 320), *DARK), z=60))
    # Main shot clock housing (780 x 180 x 800)
    parts.append(s3d.at(s3d.material(s3d.box("clock_housing", 780, 180, 800), *DARK), z=380))
    # Red 7-segment display screen
    parts.append(s3d.at(s3d.material(s3d.box("shot_display", 640, 24, 420), *RED), y=-92, z=620))
    # Yellow horn rim at top
    parts.append(s3d.at(s3d.material(s3d.box("horn_rim", 780, 200, 40), *YELLOW), z=1140))
    return s3d.assembly("ev_scoreboard_shot_clock_24sec", *parts)
