"""ss_floor_ramp — 3000 x 3000 x 300 stepped deck rising toward +Y.

Six stacked full-width slabs form a stepped wedge: each step is 3000 x 500
in plan (y -1500 + 500*i .. -1000 + 500*i) and 50*(i+1) tall (z 0..50/100/
.../300), so the deck climbs 300 mm over the tile in six 50 mm risers —
the PS2-appropriate ramp read. Six boxes, no cuts; convexHull colliders
(one 8-vertex box hull per step).
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")


def build():
    steps = []
    for i in range(6):
        step = s3d.material(
            s3d.at(s3d.box(f"ramp_step_{i + 1}", 3000, 500, 50 * (i + 1)),
                   y=-1250 + 500 * i, z=0), *CHALK, roughness=0.9)
        steps.append(step)

    return s3d.assembly("ss_floor_ramp", *steps)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_floor_ramp_3x3x0.3.glb")
