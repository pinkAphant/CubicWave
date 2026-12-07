"""ss_wall_pillar — 400 x 400 x 3000 faceted octagon wall pillar.

Octagon column polygon(8, 400) x 2600 (z 200..2800) chalk between slate
plinth and cap, both 22.5 deg-rotated octagons (flats on the axes, corners
r 216.4): the flats hold the 400 envelope exactly while the corners alternate
against the column corners for a faceted pilaster read. No cuts.
"""
import math

import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
SLATE = ("painted_metal", "#23282D")

# corners of an octagon whose flats sit at +/-200 (bbox exactly 400 x 400)
R = 200.0 / math.cos(math.pi / 8)
PLINTH = [(R * math.cos(math.pi / 8 + k * math.pi / 4),
           R * math.sin(math.pi / 8 + k * math.pi / 4)) for k in range(8)]


def build():
    base = s3d.material(s3d.extrude("pillar_base", s3d.poly(PLINTH), 200), *SLATE)
    column = s3d.material(s3d.at(s3d.extrude("pillar_column", s3d.polygon(8, 400), 2600), z=200),
                          *CHALK, roughness=0.9)
    cap = s3d.material(s3d.at(s3d.extrude("pillar_cap", s3d.poly(PLINTH), 200), z=2800), *SLATE)

    return s3d.assembly("ss_wall_pillar", base, column, cap)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_wall_pillar_0.4x0.4x3.glb")
