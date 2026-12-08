"""Open 3-tier cantilever fishing tackle box displaying colorful lures and bobbers."""
import sand3d as s3d

BLUE = ("plastic", "#2357A8")
WHITE = ("plastic", "#F4F4F0")
RED = ("glossy_plastic", "#D6342C")
GOLD = ("glossy_plastic", "#E8B830")
TEAL = ("glossy_plastic", "#2A9D8F")
ORANGE = ("glossy_plastic", "#F48C42")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    parts = []
    # Lower blue box (420 x 240 x 110 at z=0)
    lower_box = s3d.at(
        s3d.material(s3d.box("tackle_lower_box", 420, 240, 110), *BLUE),
        z=0,
    )
    parts.append(lower_box)

    # Stepped white trays cantilevered forward and up
    tray_1 = s3d.at(
        s3d.material(s3d.box("tackle_tray_1", 400, 220, 44), *WHITE),
        y=-20,
        z=110,
    )
    tray_2 = s3d.at(
        s3d.material(s3d.box("tackle_tray_2", 360, 190, 44), *WHITE),
        y=-40,
        z=154,
    )
    parts.extend([tray_1, tray_2])

    # Red/white bobbers and spinners on trays
    with s3d.facets(8):
        for i, bx in enumerate([-140, -70, 0, 70, 140]):
            bobber = s3d.at(
                s3d.material(s3d.sphere(f"bobber_{i}", 36), *RED),
                x=bx,
                y=-80,
                z=154,
            )
            parts.append(bobber)

        for i, sx in enumerate([-120, -40, 40, 120]):
            spinner = s3d.at(
                s3d.material(s3d.cylinder(f"spinner_{i}", 28, 18), *(RED if i % 2 == 0 else GOLD)),
                x=sx,
                y=-100,
                z=198,
            )
            parts.append(spinner)

    # Teal and orange lures on top tray
    for i, lx in enumerate([-100, 0, 100]):
        lure = s3d.at(
            s3d.material(s3d.box(f"lure_{i}", 48, 24, 24), *(TEAL if i % 2 == 0 else ORANGE)),
            x=lx,
            y=-40,
            z=198,
        )
        parts.append(lure)

    return s3d.assembly("hobby_tackle_box_cantilever_open", *parts)
