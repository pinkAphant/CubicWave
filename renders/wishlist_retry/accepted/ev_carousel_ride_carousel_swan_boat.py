"""Stylized low-poly carousel swan ride boat with arched neck prow and brass grab bar."""
import sand3d as s3d

WHITE = ("painted_metal", "#F4F2EC")
BRASS = ("brass", "#D8AE42")
ORANGE = ("painted_metal", "#E87A24")
DARK = ("painted_metal", "#22262C")


def build():
    parts = []
    with s3d.facets(8):
        # Twin hull pontoons seated at z=0
        for sx in (-1, 1):
            pontoon = s3d.at(
                s3d.material(s3d.cylinder(f"swan_pontoon_{sx}", 140, 1180), *WHITE),
                x=sx * 340,
                y=0,
                z=70,
                rx=90,
            )
            parts.append(pontoon)

        # Faceted swan ride tub (hollowed boat hull)
        tub_outer = s3d.at(
            s3d.material(s3d.box("swan_ride_tub", 740, 1120, 420), *WHITE),
            y=-60,
            z=140,
        )
        tub_cut = s3d.at(
            s3d.box("swan_tub_cavity", 620, 1000, 360),
            y=-60,
            z=220,
        )
        tub = s3d.cut(tub_outer, tub_cut)
        parts.append(tub)

        # Graceful arched swan neck prow + head + beak reaching z=1450
        neck_1 = s3d.at(
            s3d.material(s3d.cylinder("swan_neck_lower", 150, 620), *WHITE),
            y=420,
            z=280,
            rx=-18,
        )
        neck_2 = s3d.at(
            s3d.material(s3d.cylinder("swan_neck_upper", 130, 480), *WHITE),
            y=620,
            z=820,
            rx=14,
        )
        head = s3d.at(
            s3d.material(s3d.sphere("swan_head", 220), *WHITE),
            y=560,
            z=1230,
        )
        beak = s3d.at(
            s3d.material(s3d.cone("swan_beak", 90, 140, d2=24), *ORANGE),
            y=660,
            z=1310,
            rx=-90,
        )
        parts.extend([neck_1, neck_2, head, beak])

        # Feathered wing sides
        for sx in (-1, 1):
            wing = s3d.at(
                s3d.material(s3d.box(f"swan_wing_{sx}", 60, 560, 260), *WHITE),
                x=sx * 390,
                y=-80,
                z=340,
            )
            parts.append(wing)

        # Brass grab bar across front of tub
        grab_bar = s3d.at(
            s3d.material(s3d.cylinder("swan_brass_grab_bar", 36, 620), *BRASS),
            x=-310,
            y=440,
            z=420,
            ry=90,
        )
        parts.append(grab_bar)

    return s3d.assembly("ev_carousel_ride_carousel_swan_boat", *parts)
