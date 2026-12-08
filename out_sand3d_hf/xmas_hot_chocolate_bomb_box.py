"""Open-window red gift box displaying six icing-drizzled chocolate bombs."""
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 210, 140, 85
RED = ("fabric", "#b82525")
GLASS = ("glass", "#e6f4f8")
CHOC = ("oak", "#4a2c1a")
SNOW = ("snow", "#faf7f2")


def build():
    parts = [s3d.at(s3d.material(s3d.box("gift_box_floor", 210, 140, 12), *RED), z=0)]
    parts.extend([
        s3d.at(s3d.material(s3d.box("gift_box_back", 210, 12, 73), *RED), y=64, z=12),
        s3d.at(s3d.material(s3d.box("gift_box_left", 12, 116, 73), *RED), x=-99, z=12),
        s3d.at(s3d.material(s3d.box("gift_box_right", 12, 116, 73), *RED), x=99, z=12),
        s3d.at(s3d.material(s3d.box("window_bottom_rail", 186, 12, 12), *RED), y=-64, z=12),
        s3d.at(s3d.material(s3d.box("window_top_rail", 186, 12, 12), *RED), y=-64, z=73),
        s3d.at(s3d.material(s3d.box("window_left_jamb", 12, 12, 49), *RED), x=-87, y=-64, z=24),
        s3d.at(s3d.material(s3d.box("window_right_jamb", 12, 12, 49), *RED), x=87, y=-64, z=24),
        s3d.at(s3d.material(s3d.box("display_window_glass_pane", 162, 8, 49), *GLASS), y=-64, z=24),
    ])
    with s3d.facets(8):
        for row, y in enumerate((-28, 28)):
            for col, x in enumerate((-60, 0, 60)):
                n = row*3+col+1
                bomb = s3d.revolve(f"chocolate_cocoa_bomb_{n}", s3d.poly([(0, 0), (24, 8), (20, 40), (0, 48)]))
                parts.append(s3d.at(s3d.material(bomb, *CHOC), x=x, y=y, z=12))
                if col == 0:
                    parts.append(s3d.material(s3d.wire(f"snow_icing_drizzle_{n}", [(x-18, y-8, 47), (x-6, y+8, 58), (x+127, y-8, 58), (x+138, y+8, 47)], 8), *SNOW))
    return s3d.assembly("xmas_hot_chocolate_bomb_box", *parts)
