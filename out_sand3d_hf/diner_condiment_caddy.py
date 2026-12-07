"""Diner tabletop chrome wire condiment caddy with ketchup, mustard, hot sauce, shakers, and sugar holder."""
import sand3d as s3d

CHROME = ("chrome", "#D2D8DE")
KETCHUP = ("glossy_plastic", "#CF2A27")
MUSTARD = ("glossy_plastic", "#E8B923")
HOT_SAUCE = ("glass", "#8B241C")
GREEN_CAP = ("plastic", "#2A7A3E")
GLASS_CLR = ("glass", "#DCE4E8")
CERAMIC = ("ceramic", "#F4F2EC")


def build():
    parts = []
    # Chrome wire basket base + perimeter rails + central carry arch (240 x 180 x 240)
    parts.append(s3d.at(s3d.material(s3d.box("caddy_base", 240, 180, 14), *CHROME), z=0))
    for sx in (-114, 114):
        for sy in (-84, 84):
            parts.append(s3d.at(s3d.material(s3d.box(f"rail_post_{sx}_{sy}", 12, 12, 76), *CHROME), x=sx, y=sy, z=14))
    parts.append(s3d.at(s3d.material(s3d.box("rail_front", 216, 12, 12), *CHROME), y=-84, z=78))
    parts.append(s3d.at(s3d.material(s3d.box("rail_back", 216, 12, 12), *CHROME), y=84, z=78))
    parts.append(s3d.at(s3d.material(s3d.box("rail_left", 12, 156, 12), *CHROME), x=-114, z=78))
    parts.append(s3d.at(s3d.material(s3d.box("rail_right", 12, 156, 12), *CHROME), x=114, z=78))

    # Central carry handle arch (z=14..240)
    parts.append(s3d.at(s3d.material(s3d.box("handle_post_l", 12, 12, 214), *CHROME), x=-24, z=14))
    parts.append(s3d.at(s3d.material(s3d.box("handle_post_r", 12, 12, 214), *CHROME), x=24, z=14))
    parts.append(s3d.at(s3d.material(s3d.box("handle_top", 60, 14, 12), *CHROME), z=228))

    # Ketchup & Mustard squeeze bottles (d=58, h=190)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("ketchup_body", 58, 140), *KETCHUP), x=-64, y=-42, z=14))
        parts.append(s3d.at(s3d.material(s3d.cone("ketchup_nozzle", 58, 50, d2=12), *KETCHUP), x=-64, y=-42, z=154))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mustard_body", 58, 140), *MUSTARD), x=-64, y=42, z=14))
        parts.append(s3d.at(s3d.material(s3d.cone("mustard_nozzle", 58, 50, d2=12), *MUSTARD), x=-64, y=42, z=154))

        # Slim hot sauce bottle
        parts.append(s3d.at(s3d.material(s3d.cylinder("hot_sauce_body", 38, 130), *HOT_SAUCE), x=12, y=48, z=14))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hot_sauce_cap", 24, 24), *GREEN_CAP), x=12, y=48, z=144))

        # Salt & pepper shakers
        for idx, sx in enumerate((12, 62), 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"shaker_glass_{idx}", 36, 76), *GLASS_CLR), x=sx, y=-44, z=14))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"shaker_cap_{idx}", 38, 16), *CHROME), x=sx, y=-44, z=90))

    # Sugar-packet holder box
    parts.append(s3d.at(s3d.material(s3d.box("sugar_holder", 62, 54, 58), *CERAMIC), x=68, y=38, z=14))

    return s3d.assembly("diner_condiment_caddy", *parts)
