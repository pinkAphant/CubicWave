"""Lighted acrylic penguin ice-fishing yard sculpture."""
import sand3d as s3d

SNOW = ("snow", "#EEF4F7")
ICE = ("glass", "#38BDF8")
PENGUIN = ("plastic", "#1E2226")
BELLY = ("snow", "#F8FAFC")
BEAK = ("plastic", "#F59E0B")
ROD = ("oak", "#A47647")
LINE = ("plastic", "#CBD5E1")


def build():
    parts = []
    # Snow ice-block base (340 x 280 x 120) with carved fishing hole
    base = s3d.at(s3d.box("snow_ice_block", 340, 280, 120), z=0)
    hole = s3d.at(s3d.cylinder("fishing_hole_tool", 110, 120), x=90, z=0)
    base = s3d.cut(base, hole)
    parts.append(s3d.material(base, *SNOW))

    # Glowing cyan ice water inside fishing hole
    with s3d.facets(8):
        water = s3d.at(s3d.cylinder("fishing_hole_water", 104, 100), x=90, z=10)
        parts.append(s3d.material(water, *ICE))

    with s3d.facets(8):
        # Faceted penguin seated on snow base
        body = s3d.at(s3d.sphere("penguin_body", 200), x=-40, z=110)
        head = s3d.at(s3d.sphere("penguin_head", 140), x=-40, z=280)
        belly = s3d.at(s3d.sphere("penguin_belly", 140), x=-40, y=-45, z=140)
        flip_l = s3d.at(s3d.sphere("penguin_flipper_l", 60), x=-130, z=200)
        flip_r = s3d.at(s3d.sphere("penguin_flipper_r", 60), x=50, z=200)
        beak = s3d.at(s3d.cone("penguin_beak", 40, 40, d2=10), x=-40, y=-65, z=330, rx=90)
        parts.extend([
            s3d.material(body, *PENGUIN),
            s3d.material(head, *PENGUIN),
            s3d.material(belly, *BELLY),
            s3d.material(flip_l, *PENGUIN),
            s3d.material(flip_r, *PENGUIN),
            s3d.material(beak, *BEAK),
        ])

    # Wooden fishing rod held by flipper + line into hole
    rod = s3d.at(s3d.box("fishing_rod", 16, 16, 320), x=60, y=-20, z=200, ry=-35)
    line = s3d.at(s3d.box("fishing_line", 10, 10, 180), x=160, y=-20, z=20)
    parts.extend([
        s3d.material(rod, *ROD),
        s3d.material(line, *LINE),
    ])

    return s3d.assembly("xmas_penguin_ice_fishing", *parts)
