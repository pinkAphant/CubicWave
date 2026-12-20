"""Open woven wicker knitting basket with four yarn balls and birch needles."""
import sand3d as s3d

WICKER = ("oak", "#B58352")
YARN_COLORS = [
    ("fabric", "#FF5983"),
    ("fabric", "#FFCA3A"),
    ("fabric", "#38B6FF"),
    ("fabric", "#F4F4F0"),
]
BIRCH = ("birch", "#D9BA8C")

WIDTH = 340
DEPTH = 340
HEIGHT = 290


def build():
    parts = []
    with s3d.facets(8):
        # Woven wicker basket base and open rim
        base = s3d.at(s3d.material(s3d.cylinder("basket_base", 270, 24), *WICKER), z=0)
        wall = s3d.at(s3d.material(s3d.tube("basket_wall", 290, 250, 220), *WICKER), z=24)
        rim = s3d.at(s3d.material(s3d.torus("basket_rim", 290, 24), *WICKER), z=244)
        parts.extend([base, wall, rim])

        # 4 yarn balls resting inside the open basket
        yarn_pos = [
            (-52, -48, 110),
            (52, -48, 110),
            (-48, 52, 110),
            (52, 52, 110),
        ]
        for idx, (mat, col) in enumerate(YARN_COLORS):
            x, y, z = yarn_pos[idx]
            yarn = s3d.at(s3d.material(s3d.sphere(f"yarn_ball_{idx}", 110), mat, col), x=x, y=y, z=z)
            parts.append(yarn)

        # 2 wooden knitting needles resting across the top rim
        for idx, nx in enumerate([-36, 36]):
            needle = s3d.at(
                s3d.material(s3d.cylinder(f"knitting_needle_{idx}", 12, 340), *BIRCH),
                x=nx,
                y=170,
                z=272,
                rx=90,
            )
            parts.append(needle)

    return s3d.assembly("cozy_knitting_basket_yarn_needles", *parts)
