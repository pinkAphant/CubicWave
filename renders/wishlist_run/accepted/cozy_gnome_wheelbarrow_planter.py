"""Rustic wooden mini wheelbarrow planter overflowing with marigolds."""
import sand3d as s3d

OAK = ("oak", "#8C522B")
SOIL = ("soil", "#3B281A")
LEAF = ("leaf", "#248A3E")
MARIGOLD_ORANGE = ("glossy_plastic", "#FF924C")
MARIGOLD_YELLOW = ("glossy_plastic", "#FFCA3A")
STEEL = ("brushed_steel", "#7A828A")
RUBBER = ("rubber", "#222428")

W, D, H = 460, 240, 310


def build():
    parts = []
    # Pneumatic wheel at front (+X) seated at z=0
    with s3d.facets(8):
        wheel = s3d.at(
            s3d.material(s3d.cylinder("wheel_tire", 110, 44), *RUBBER),
            x=176,
            y=0,
            z=55,
            rx=90,
        )
        hub = s3d.at(
            s3d.material(s3d.cylinder("wheel_hub", 44, 52), *STEEL),
            x=176,
            y=0,
            z=55,
            rx=90,
        )
        parts.extend([wheel, hub])

    # Twin steel legs + front axle bar connecting wheel to tub
    for side, sy in [("left", -68), ("right", 68)]:
        leg = s3d.at(
            s3d.material(s3d.box(f"barrow_leg_{side}", 24, 24, 140), *STEEL),
            x=150,
            y=sy,
            z=0,
        )
        parts.append(leg)

    axle = s3d.at(
        s3d.material(s3d.box("front_axle_bar", 24, 160, 24), *STEEL),
        x=150,
        y=0,
        z=43,
    )
    parts.append(axle)

    # Oak barrow tub (open-top) + twin handles extending to -X
    tub_floor = s3d.at(
        s3d.material(s3d.box("barrow_tub_floor", 280, 180, 20), *OAK),
        x=-10,
        y=0,
        z=110,
    )
    tub_side_l = s3d.at(
        s3d.material(s3d.box("barrow_tub_side_l", 280, 18, 110), *OAK),
        x=-10,
        y=-81,
        z=130,
    )
    tub_side_r = s3d.at(
        s3d.material(s3d.box("barrow_tub_side_r", 280, 18, 110), *OAK),
        x=-10,
        y=81,
        z=130,
    )
    tub_front = s3d.at(
        s3d.material(s3d.box("barrow_tub_front", 18, 144, 110), *OAK),
        x=121,
        y=0,
        z=130,
    )
    tub_back = s3d.at(
        s3d.material(s3d.box("barrow_tub_back", 18, 144, 110), *OAK),
        x=-141,
        y=0,
        z=130,
    )
    handle_l = s3d.at(
        s3d.material(s3d.box("barrow_handle_l", 180, 24, 24), *OAK),
        x=-220,
        y=-72,
        z=200,
    )
    handle_r = s3d.at(
        s3d.material(s3d.box("barrow_handle_r", 180, 24, 24), *OAK),
        x=-220,
        y=72,
        z=200,
    )
    parts.extend([tub_floor, tub_side_l, tub_side_r, tub_front, tub_back, handle_l, handle_r])

    # Soil bed inside tub
    soil_bed = s3d.at(
        s3d.material(s3d.box("planter_soil_bed", 240, 140, 44), *SOIL),
        x=-10,
        y=0,
        z=130,
    )
    parts.append(soil_bed)

    # Lush leafy foliage mound
    foliage = s3d.at(
        s3d.material(s3d.box("marigold_foliage", 220, 130, 56), *LEAF),
        x=-10,
        y=0,
        z=174,
    )
    parts.append(foliage)

    # Bright marigold blooms reaching z=310
    with s3d.facets(6):
        for idx, (bx, by, bz, mat) in enumerate(
            [
                (-70, -28, 260, MARIGOLD_ORANGE),
                (-10, 24, 266, MARIGOLD_YELLOW),
                (50, -20, 258, MARIGOLD_ORANGE),
                (10, -34, 254, MARIGOLD_YELLOW),
                (-40, 30, 256, MARIGOLD_ORANGE),
            ]
        ):
            bloom = s3d.at(
                s3d.material(s3d.sphere(f"marigold_bloom_{idx}", 48), *mat),
                x=bx,
                y=by,
                z=bz,
            )
            parts.append(bloom)

    return s3d.assembly("cozy_gnome_wheelbarrow_planter", *parts)
