"""Hinged walnut dartboard cabinet with open doors and chalkboard score panels."""
import sand3d as s3d

WALNUT = ("walnut", "#6a482e")
CHALK = ("painted_metal", "#22262a")
FABRIC = ("fabric", "#22252a")
BRASS = ("brass", "#d4af37")

WIDTH = 580
DEPTH = 110
HEIGHT = 620


def build():
    parts = []
    # Outer walnut cabinet shell (580 x 110 x 620)
    back = s3d.at(s3d.material(s3d.box("cabinet_back", WIDTH, 16, HEIGHT), *WALNUT), y=47, z=0)
    left = s3d.at(s3d.material(s3d.box("cabinet_left", 16, 94, HEIGHT), *WALNUT), x=-282, y=-8, z=0)
    right = s3d.at(s3d.material(s3d.box("cabinet_right", 16, 94, HEIGHT), *WALNUT), x=282, y=-8, z=0)
    top = s3d.at(s3d.material(s3d.box("cabinet_top", 548, 94, 16), *WALNUT), y=-8, z=604)
    bot = s3d.at(s3d.material(s3d.box("cabinet_bot", 548, 94, 16), *WALNUT), y=-8, z=0)
    parts.extend([back, left, right, top, bot])

    # Fabric bristle dartboard seated against back panel
    with s3d.facets(12):
        board = s3d.at(
            s3d.material(s3d.cylinder("fabric_dartboard", 380, 24), *FABRIC),
            y=39, z=310, rx=90,
        )
        bullseye = s3d.at(
            s3d.material(s3d.cylinder("brass_bullseye", 48, 12), *BRASS),
            y=15, z=310, rx=90,
        )
        parts.extend([board, bullseye])

    # Two chalkboard score panels mounted on inner side walls
    for side, sx in [("left", -272), ("right", 272)]:
        panel = s3d.at(
            s3d.material(s3d.box(f"chalk_score_{side}", 12, 76, 260), *CHALK),
            x=sx, y=-8, z=180,
        )
        parts.append(panel)

    # Two open hinged walnut doors swung outward at 105 degrees
    for side, hx, sign in [("left", -282, -1), ("right", 282, 1)]:
        door = s3d.at(
            s3d.material(s3d.box(f"open_door_{side}", 280, 16, 580), *WALNUT),
            x=hx, y=-48, z=20, rz=sign * 105,
        )
        parts.append(door)

    return s3d.assembly("dartboard_cabinet_wood", *parts)
