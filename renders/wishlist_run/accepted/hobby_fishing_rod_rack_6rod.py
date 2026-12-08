"""Wooden circular/linear floor fishing rod rack holding 6 rigged rods and reels."""
import sand3d as s3d

OAK = ("oak", "#8C522B")
CORK = ("rubber", "#B58352")
CHROME = ("chrome", "#D8DEE6")
DARK = ("painted_metal", "#22262C")
ROD = ("painted_metal", "#3A424A")


def build():
    parts = []
    # Oak base plinth (520 x 260 x 48 at z=0)
    parts.append(s3d.at(s3d.material(s3d.box("rack_base", 520, 260, 48), *OAK), z=0))
    # Rear vertical oak upright post (z=48..1360)
    parts.append(s3d.at(s3d.material(s3d.box("rack_upright", 64, 64, 1312), *OAK), x=210, y=80, z=48))
    # Top oak clip bar (520 x 60 x 40 at z=1320..1360)
    parts.append(s3d.at(s3d.material(s3d.box("rack_top_bar", 520, 60, 40), *OAK), x=0, y=80, z=1320))

    # 6 rigged fishing rods with cork grips, chrome spinning reels, and tapered rods
    with s3d.facets(8):
        for i in range(6):
            rx = -210 + i * 84
            ry = -40 + (i % 2) * 24
            # Lower rubber/cork grip
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cork_grip_{i}", 26, 220), *CORK), x=rx, y=ry, z=48))
            # Chrome spinning reel body + spool
            parts.append(s3d.at(s3d.material(s3d.box(f"reel_body_{i}", 44, 56, 72), *CHROME), x=rx, y=ry - 24, z=268))
            # Tapered dark rod shaft rising to top bar
            parts.append(s3d.at(s3d.material(s3d.cone(f"rod_shaft_{i}", 16, 1000, d2=6), *ROD), x=rx, y=ry, z=340))

    return s3d.assembly("hobby_fishing_rod_rack_6rod", *parts)
