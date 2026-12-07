"""C12 pitched cap over triangular bays: 3000 x 2598.076 x 1500 hip roof.

The equilateral plan (base edge at the front, h = 1500 * sqrt(3)) under a
45-degree gable whose ridge runs along X at mid-depth: a hip cap with a
~200 mm fascia band at all three corners. The plan prism is bottom-chamfered
before the intersect (the boolean's own edges chamfer unpredictably), then the
ridge gets flanking grooves and each slope three plank seams.
"""
import math

import sand3d as s3d

SIDE, RISE = 3000, 1500
H = 1500 * math.sqrt(3)             # 2598.076..., the exact triangle height
CH = 16                             # bottom rim chamfer on the plan prism
GROW_X, GROW_Y = CH / 2, CH * math.sqrt(3) / 2
WOOD = ("pine", "#7a5c3a")


def build():
    prism = s3d.extrude("cap", s3d.poly([(-(SIDE / 2 + GROW_X), -H / 2),
                                         (SIDE / 2 + GROW_X, -H / 2),
                                         (0, H / 2 + GROW_Y)]), RISE)
    s3d.chamfer(prism, CH, "bottom side")
    gable = s3d.at(s3d.wedge("gable", SIDE, SIDE, RISE, top=0), rz=90)
    cap = s3d.intersect(s3d.material(prism, *WOOD), gable)
    cap = s3d.material(cap, *WOOD)
    tools = []
    sunk = 1.0 / math.sqrt(2)
    for y, z in ((1125, 375), (750, 750), (375, 1125), (45, 1455)):
        tools.append(s3d.at(s3d.box("seam", 2 * RISE, 30, 16), rx=-45, y=y - sunk, z=z - sunk,
                            anchor="+Z"))
        tools.append(s3d.at(s3d.box("seam", 2 * RISE, 30, 16), rx=45, y=-y + sunk, z=z - sunk,
                            anchor="+Z"))
    cap = s3d.cut(cap, *tools)
    return s3d.assembly("roof_tri_3m", cap)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/roof_triangle_3m.glb")
