"""C12 equilateral-triangle foundation: 3000 x 2598.076 x 200 concrete deck.

The honeycomb triangle: three 3000 mm snap edges, h = 1500 * sqrt(3). The top
rim is chamfered 16 mm, so the outline is pre-grown by half the chamfer per
side (and sqrt(3)/2 of it at the apex) to land the bbox exactly on the module.
Three snap sockets sink 20 mm near the corners.
"""
import math

import sand3d as s3d

SIDE, T = 3000, 200
H = 1500 * math.sqrt(3)       # 2598.076..., the exact triangle height
CH = 16                       # top rim chamfer
GROW_X, GROW_Y = CH / 2, CH * math.sqrt(3) / 2   # chamfer pull-in, compensated
CONCRETE = ("concrete", "#9a958a")


def build():
    slab = s3d.material(s3d.extrude(
        "slab", s3d.poly([(-(SIDE / 2 + GROW_X), -H / 2),
                          (SIDE / 2 + GROW_X, -H / 2),
                          (0, H / 2 + GROW_Y)]), T), *CONCRETE)
    s3d.chamfer(slab, CH, "top side")
    sockets = [s3d.at(s3d.cylinder("socket", 120, 40), x=sx, y=-H / 2 + 240, z=T - 20)
               for sx in (-1250, 1250)]
    sockets.append(s3d.at(s3d.cylinder("socket", 120, 40), x=0, y=H / 2 - 250, z=T - 20))
    slab = s3d.cut(slab, *sockets)
    return s3d.assembly("found_tri_3m", slab)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/foundation_triangle_3m.glb")
