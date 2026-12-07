"""ss_floor_tri — C12 equilateral station floor deck: 3000 x 2598.076 x 200.

Exact triangle (h = 1500*sqrt(3)), outline pre-grown for the 12 mm top chamfer,
slate-chalk hull, and three orange corner tabs recessed 2 mm into shallow
pockets near the corners — each tab its own part (one clean hull collider).
No plank grooves, no joist cuts.
"""
import math

import sand3d as s3d

SIDE, T, CH = 3000, 200, 12
H = 1500 * math.sqrt(3)            # 2598.076..., the exact triangle height
GROW_X, GROW_Y = CH / 2, CH * math.sqrt(3) / 2
CHALK = ("painted_metal", "#DCE2DD")
ORANGE = ("painted_metal", "#D85A2A")

TAB_CENTRES = [(-1275, -1169), (1275, -1169), (0, 1040)]


def build():
    deck = s3d.material(s3d.extrude(
        "floor_deck", s3d.poly([(-(SIDE / 2 + GROW_X), -H / 2),
                                (SIDE / 2 + GROW_X, -H / 2),
                                (0, H / 2 + GROW_Y)]), T), *CHALK, roughness=0.9)
    s3d.chamfer(deck, CH, "top side")

    deck = s3d.cut(deck, *[s3d.at(s3d.box("tab_pocket", 124, 124, 12), x=cx, y=cy, z=190)
                           for cx, cy in TAB_CENTRES])
    tabs = [s3d.material(
        s3d.at(s3d.box(f"floor_tab_{chr(97 + i)}", 120, 120, 6), x=cx, y=cy, z=192), *ORANGE)
        for i, (cx, cy) in enumerate(TAB_CENTRES)]

    return s3d.assembly("ss_floor_tri", deck, *tabs)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_floor_tri_3m.glb")
