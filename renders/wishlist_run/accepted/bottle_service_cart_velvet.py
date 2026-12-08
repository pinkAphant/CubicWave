"""Rolling brass VIP bottle-service cart with glass shelves, ice well, and glowing rail."""
import sand3d as s3d

BRASS = ("brass", "#C49C42")
GLASS = ("glass", "#D8EEF4")
ICE = ("snow", "#EAF6FA")
LIGHT = ("light", "#FFE45E")
RUBBER = ("rubber", "#22252A")

WIDTH = 860
DEPTH = 480
HEIGHT = 880


def build():
    parts = []
    # Four casters at z=0..60
    with s3d.facets(8):
        for sx in (-380, 380):
            for sy in (-190, 190):
                caster = s3d.at(
                    s3d.material(s3d.cylinder(f"caster_{sx}_{sy}", 60, 36), *RUBBER),
                    x=sx,
                    y=sy,
                    z=0,
                )
                parts.append(caster)

    # Four brass corner posts (z=60..840)
    for sx in (-410, 410):
        for sy in (-220, 220):
            post = s3d.at(
                s3d.material(s3d.box(f"post_{sx}_{sy}", 40, 40, 780), *BRASS),
                x=sx,
                y=sy,
                z=60,
            )
            parts.append(post)

    # Lower glass shelf (z=220..240)
    lower_shelf = s3d.at(
        s3d.material(s3d.box("lower_glass_shelf", WIDTH, DEPTH, 20), *GLASS),
        z=220,
    )
    # Ice well basin on lower shelf (z=240..340)
    ice_well = s3d.at(
        s3d.material(s3d.box("ice_well", 320, 280, 100), *ICE),
        x=-180,
        z=240,
    )
    # Upper glass shelf (z=540..560)
    upper_shelf = s3d.at(
        s3d.material(s3d.box("upper_glass_shelf", WIDTH, DEPTH, 20), *GLASS),
        z=540,
    )
    # Glowing brass light rail on top (z=840..880)
    light_rail = s3d.at(
        s3d.material(s3d.box("light_rail", WIDTH, DEPTH, 40), *LIGHT),
        z=840,
    )
    parts.extend([lower_shelf, ice_well, upper_shelf, light_rail])

    return s3d.assembly("bottle_service_cart_velvet", *parts)
