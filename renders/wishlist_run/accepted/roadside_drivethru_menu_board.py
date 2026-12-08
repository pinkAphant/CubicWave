"""Illuminated 3-panel drive-thru menu board with twin posts and awning."""
import sand3d as s3d

FRAME = ("painted_metal", "#26282C")
LIGHT = ("light", "#FFF2D8")
ACCENT = ("painted_metal", "#D42626")


def build():
    parts = []
    # Twin steel posts seated at z=0
    for sx in (-880, 880):
        parts.append(s3d.at(s3d.material(s3d.box(f"board_post_{sx}", 90, 90, 1720), *FRAME), x=sx, y=40, z=0))

    # Main backlit menu board frame (2140 x 120 x 1240)
    parts.append(s3d.at(s3d.material(s3d.box("menu_backing", 2140, 120, 1240), *FRAME), y=40, z=740))
    # 3 illuminated menu panels
    for px in (-680, 0, 680):
        parts.append(s3d.at(s3d.material(s3d.box(f"menu_panel_{px}", 620, 24, 1040), *LIGHT), x=px, y=-26, z=840))

    # Overhanging awning canopy at z=1980
    parts.append(s3d.at(s3d.material(s3d.box("awning_canopy", 2140, 360, 60), *ACCENT), y=-20, z=1920))

    return s3d.assembly("roadside_drivethru_menu_board", *parts)
