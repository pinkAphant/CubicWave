"""ss_stairs — 3000 x 3000 x 3000 flight of eight steps rising toward +Y.

Steps are 1200 wide (x -600..600), 375 deep and 375*(i+1) tall (8 x 375 =
3000 run and rise), so the top tread lands at the ceiling datum. Steps 1/4/7
carry orange nosings: a 1200 x 60 x 60 lip flush with the riser plane and
tread top (the chalk tread is shortened 60 mm so nothing overlaps), floating
315 mm clear of the tread below like a real nosing overhang. Slate base
skirts 900 x 3000 x 150 flank the flight at x +/-[600, 1500] and define the
full envelope. Thirteen boxes, no cuts; convexHull colliders (8-vertex hulls).
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
SLATE = ("painted_metal", "#23282D")
ORANGE = ("painted_metal", "#D85A2A")

NOSED = (1, 4, 7)


def build():
    parts = []
    nose_i = 0
    for k in range(1, 9):
        front = -1500 + 375 * (k - 1)
        if k in NOSED:
            tread = s3d.material(
                s3d.at(s3d.box(f"stair_step_{k}", 1200, 315, 375 * k),
                       y=front + 60 + 157.5, z=0), *CHALK, roughness=0.9)
            nose_i += 1
            nosing = s3d.material(
                s3d.at(s3d.box(f"stair_nosing_{nose_i}", 1200, 60, 60),
                       y=front + 30, z=375 * k - 60), *ORANGE)
            parts += [tread, nosing]
        else:
            tread = s3d.material(
                s3d.at(s3d.box(f"stair_step_{k}", 1200, 375, 375 * k),
                       y=front + 187.5, z=0), *CHALK, roughness=0.9)
            parts.append(tread)

    skirt_l = s3d.material(
        s3d.at(s3d.box("stair_skirt_l", 900, 3000, 150), x=-1050, z=0), *SLATE)
    skirt_r = s3d.material(
        s3d.at(s3d.box("stair_skirt_r", 900, 3000, 150), x=1050, z=0), *SLATE)
    parts += [skirt_l, skirt_r]

    return s3d.assembly("ss_stairs", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_stairs_3x3x3.glb")
