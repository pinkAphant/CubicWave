"""C12 A-frame cabin, 3x3 m cell: concrete slab, two steep 3-4-5-ish timber panels meeting
at a 3.0 m ridge, pine triangular gables front and back, cut door, ridge beam."""
import math

import sand3d as s3d

CELL = 3000
SLAB_H = 200
RUN, RISE = 1500, 3000                 # half-base and height of the A
SLOPE = 3354                           # panel length (hypotenuse, integer mm)
PANEL_T = 120
RIDGE_Z = SLAB_H + RISE                # 3200
DOOR_W, DOOR_H = 800, 2000


def build():
    parts = []
    slab = s3d.material(s3d.box("foundation_slab", CELL, CELL, SLAB_H), "concrete")
    parts.append(s3d.at(slab, z=0))

    # triangular gables: profile drawn in XY (Y = height), extruded 100 mm, stood up with rx=90
    tri = s3d.poly([(-1350, 0), (1350, 0), (0, 2900)])
    for side, y in (("front", -1300), ("back", 1400)):
        gable = s3d.material(s3d.extrude(f"{side}_gable", tri, 100), "pine")
        parts.append(s3d.at(gable, y=y, z=SLAB_H, rx=90))
    # door through the front gable only
    door_tool = s3d.at(s3d.box("door_tool", DOOR_W, 300, DOOR_H), x=0, y=-1350, z=SLAB_H)
    parts[1] = s3d.cut(parts[1], door_tool)

    pitch = math.degrees(math.atan2(RISE, RUN))   # 63.43 deg
    for side, sy, rx in (("north", -1, pitch), ("south", 1, -pitch)):
        panel = s3d.material(s3d.box(f"roof_panel_{side}", CELL, SLOPE, PANEL_T), "bark")
        panel = s3d.at(panel, y=sy * RUN / 2, z=RIDGE_Z - RISE / 2, rx=rx)
        # clip the eave exactly to the slab edge so authored dims stay integer
        clip = s3d.at(s3d.box(f"roof_clip_{side}", CELL + 200, RUN, 6000), y=sy * RUN / 2, z=0)
        parts.append(s3d.intersect(panel, clip))
    with s3d.facets(8):
        ridge = s3d.material(s3d.cylinder("ridge_beam", 200, CELL), "walnut")
        parts.append(s3d.at(ridge, ry=90, x=-CELL / 2, y=0, z=RIDGE_Z))

    leaf = s3d.material(s3d.box("door_leaf", DOOR_W - 20, 60, DOOR_H - 20), "oak")
    parts.append(s3d.at(leaf, x=0, y=-1300, z=SLAB_H + 10))
    return s3d.assembly("c12_a_frame_cabin_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_a_frame_cabin_3x3.glb")
