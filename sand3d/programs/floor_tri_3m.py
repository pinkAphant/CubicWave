"""C12 upper-story triangle floor/ceiling deck: 3000 x 2598.076 x 200 wood deck.

The equilateral deck (h = 1500 * sqrt(3)) with a 16 mm chamfered rim — the
outline pre-grown to keep the bbox exact — plank grooves across the top and
three joist channels relieved into the underside.
"""
import math

import sand3d as s3d

SIDE, T = 3000, 200
H = 1500 * math.sqrt(3)       # 2598.076..., the exact triangle height
CH = 16
GROW_X, GROW_Y = CH / 2, CH * math.sqrt(3) / 2
PINE = ("pine", "#b08a5a")


def build():
    deck = s3d.material(s3d.extrude(
        "deck", s3d.poly([(-(SIDE / 2 + GROW_X), -H / 2),
                          (SIDE / 2 + GROW_X, -H / 2),
                          (0, H / 2 + GROW_Y)]), T), *PINE)
    s3d.chamfer(deck, CH, "top side")
    planks = [s3d.at(s3d.box("plank_line", SIDE + 200, 8, 15), y=-H / 2 + 300 * k, z=T - 10)
              for k in range(1, 8)]
    joists = [s3d.at(s3d.box("joist", SIDE + 200, 60, 40), y=-H / 2 + H * k / 4, z=-15)
              for k in (1, 2, 3)]
    deck = s3d.cut(deck, *planks, *joists)
    return s3d.assembly("floor_tri_3m", deck)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/floor_triangle_3m.glb")
