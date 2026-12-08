"""Open woven wicker knitting basket holding 4 yarn balls and wooden needles."""
import sand3d as s3d

OAK = ("oak", "#B58352")
BIRCH = ("birch", "#D9BA8C")
YARN_MATS = [
    ("fabric", "#FF5983"),
    ("fabric", "#FFCA3A"),
    ("fabric", "#38B6FF"),
    ("fabric", "#F4F4F0"),
]


def build():
    parts = []
    with s3d.facets(8):
        # Open woven wicker basket (hollowed cylinder)
        basket_outer = s3d.at(
            s3d.material(s3d.cylinder("wicker_basket", 340, 180), *OAK),
            z=0,
        )
        basket_cut = s3d.at(
            s3d.cylinder("basket_cavity", 300, 160),
            z=24,
        )
        basket = s3d.cut(basket_outer, basket_cut)
        parts.append(basket)

        # 4 yarn balls nestled inside the basket
        yarn_pos = [
            (-65, -55, 115),
            (65, -55, 115),
            (-60, 65, 115),
            (65, 60, 115),
        ]
        for idx, (pos, mat) in enumerate(zip(yarn_pos, YARN_MATS), 1):
            yarn = s3d.at(
                s3d.material(s3d.sphere(f"yarn_ball_{idx}", 115), *mat),
                x=pos[0],
                y=pos[1],
                z=pos[2],
            )
            parts.append(yarn)

        # Wooden knitting needles resting across the top
        for idx, (nx, ny, rz) in enumerate([(0, -40, 22), (10, 35, -18)], 1):
            needle = s3d.at(
                s3d.material(s3d.cylinder(f"knitting_needle_{idx}", 12, 360), *BIRCH),
                x=nx,
                y=ny,
                z=225,
                rz=rz,
                ry=90,
            )
            parts.append(needle)

    return s3d.assembly("cozy_knitting_basket_yarn_needles", *parts)
