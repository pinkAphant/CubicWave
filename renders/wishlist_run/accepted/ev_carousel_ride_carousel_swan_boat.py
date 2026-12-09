"""Stylized low-poly carousel swan boat ride with arched neck prow and brass grab bar."""
import sand3d as s3d

WHITE = ("painted_metal", "#F4F2EC")
BRASS = ("brass", "#D8AE42")
ORANGE = ("painted_metal", "#E87A24")
DARK = ("painted_metal", "#2A2E34")


def build():
    parts = []
    with s3d.facets(12):
        # Faceted swan boat tub seated at z=0
        hull = s3d.at(s3d.material(s3d.box("swan_boat_hull", 980, 1600, 420), *WHITE), z=0)
        parts.append(hull)

        # Feathered wing sides
        for side, wx in [("left", -490), ("right", 490)]:
            wing = s3d.at(
                s3d.material(s3d.box(f"swan_wing_{side}", 60, 680, 260), *WHITE),
                x=wx,
                y=60,
                z=220,
            )
            parts.append(wing)

        # Arched neck prow rising to z=1450
        neck_base = s3d.at(
            s3d.material(s3d.box("swan_neck_base", 180, 220, 620), *WHITE),
            y=-620,
            z=380,
        )
        neck_arch = s3d.at(
            s3d.material(s3d.box("swan_neck_arch", 160, 260, 480), *WHITE),
            y=-680,
            z=970,
        )
        head = s3d.at(
            s3d.material(s3d.box("swan_head", 160, 240, 140), *WHITE),
            y=-660,
            z=1310,
        )
        beak = s3d.at(
            s3d.material(s3d.box("swan_beak", 80, 120, 50), *ORANGE),
            y=-800,
            z=1350,
        )
        parts.extend([neck_base, neck_arch, head, beak])

        # Brass grab bar across rear
        grab_bar = s3d.at(
            s3d.material(s3d.box("swan_brass_grab_bar", 860, 40, 40), *BRASS),
            y=720,
            z=420,
        )
        parts.append(grab_bar)

    return s3d.assembly("ev_carousel_ride_carousel_swan_boat", *parts)
