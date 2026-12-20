"""Illuminated 3-panel drive-thru menu board seated at z=0."""
import sand3d as s3d

FRAME = ("painted_metal", "#26282C")
LIGHT = ("light", "#FFF2D8")
ACCENT = ("painted_metal", "#C8342A")


def build():
    parts = []
    # Twin steel posts (x=±920, 120x120, z=0..1680)
    with s3d.facets(8):
        for sx in (-920, 920):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"post_{sx}", 120, 1680), *FRAME), x=sx, z=0))

    # Main frame box (2140x240x480 at z=1440..1920)
    parts.append(s3d.at(s3d.material(s3d.box("main_frame", 2140, 240, 480), *FRAME), z=1440))
    # Overhanging awning roof (2140x360x60 at z=1920..1980)
    parts.append(s3d.at(s3d.material(s3d.box("awning_roof", 2140, 360, 60), *FRAME), z=1920))
    # Lower header bar (2140x240x120 at z=1320..1440)
    parts.append(s3d.at(s3d.material(s3d.box("header_bar", 2140, 240, 120), *ACCENT), z=1320))

    # 3 backlit menu panels (620x24x360 at z=1500..1860, y=-132..-108)
    for px in (-680, 0, 680):
        parts.append(s3d.at(s3d.material(s3d.box(f"menu_panel_{px}", 620, 24, 360), *LIGHT), x=px, y=-120, z=1500))

    return s3d.assembly("roadside_drivethru_menu_board", *parts)
