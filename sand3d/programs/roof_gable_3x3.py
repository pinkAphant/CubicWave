"""C12 pitched gable roof: 3000 x 3000 x 1500, ridge along X at top centre.

A 45-degree pitched prism, ridge on the bay centreline. The wedge is pre-grown
by the eave/ridge chamfer pull-in (d*sqrt(2) in depth, d/sqrt(2) in height) so
the chamfered roof lands exactly on the module. Detail: flanking ridge
grooves, three plank seams scored along each slope, and horizontal siding
grooves across both gable ends.
"""
import math

import sand3d as s3d

W, D, RISE = 3000, 3000, 1500
CH = 20                             # eave + ridge chamfer
GROW_D, GROW_H = 2 * CH / math.sqrt(2), CH / math.sqrt(2)
WOOD = ("pine", "#7a5c3a")


def slope_seams(roof, reach):
    """Three seams along each slope (45 degrees) plus two flanking the ridge.
    Tools sink 1 mm below the surface (16 deep, 15 visible) so no tool face is
    co-planar with the slope — co-planar booleans shed sub-mm^2 slivers whose
    normals round to zero and fail the Khronos validator."""
    tools = []
    sunk = 1.0 / math.sqrt(2)
    for y, z in ((1125, 375), (750, 750), (375, 1125), (45, 1455)):
        tools.append(s3d.at(s3d.box("seam", reach, 30, 16), rx=-45, y=y - sunk, z=z - sunk,
                            anchor="+Z"))
        tools.append(s3d.at(s3d.box("seam", reach, 30, 16), rx=45, y=-y + sunk, z=z - sunk,
                            anchor="+Z"))
    return s3d.cut(roof, *tools)


def build():
    roof = s3d.material(s3d.at(s3d.wedge("roof", W + GROW_D, D, RISE + GROW_H, top=0),
                               rz=90), *WOOD)
    s3d.chamfer(roof, CH, "bottom side")
    roof = slope_seams(roof, W + 100)
    for s in (+1, -1):
        roof = s3d.cut(roof, *[s3d.at(s3d.box("siding", 40, D - 300, 25),
                                      x=s * (W / 2 - 5), z=z - 12)
                               for z in (250, 500, 750, 1000, 1250)])
    return s3d.assembly("roof_gable_3x3", roof)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/roof_gable_3x3.glb")
