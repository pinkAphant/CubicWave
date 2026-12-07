"""RuneScape-grade corner tower: 1500 x 1500 x 4500, crenellated, cross loops.

Body 4050 + merlons 450 = 4500. Per edge: two merlons of 375 flush to the
corners, a 750 gap between — 2*375 + 750 = 1500 exactly. Corner merlons of
adjacent edges fuse in the join; one crown solid over one body solid.

Cross arrow loops (step 8): the body is hollowed by s3d.shell to 300 walls
(closed void — no floor or roof opening), then each of the four faces gets one
cross loop cut through its wall only: a 100 x 900 vertical slit with a 500 x 100
cross bar at its middle, z 2400..3300. Tools reach 400 deep from outside each
face so they never touch the opposite wall. Outer dims untouched.
"""
import sand3d as s3d

W, D, H = 1500, 1500, 4500
M, MH = 375, 450
BODY = 4050
WALL = 300  # shell thickness; cavity is 900 x 900
LOOP_Z, LOOP_H = 2400, 900  # vertical slit base and height
BAR_W, BAR_H = 500, 100     # cross bar width and height
STONE, STONE_D = ("concrete", "#8a8578"), ("concrete", "#7d7568")


def build(w=W, d=D, h=H):
    body = s3d.material(s3d.shell(s3d.box("body", w, d, BODY), WALL), *STONE)
    face = w / 2 - 200  # tool centre: 400-deep tool overlaps the 300 wall, stops in the void
    tools = []
    for s in (+1, -1):
        tools += [s3d.at(s3d.box("loop_v", 400, 100, LOOP_H), x=s * face, z=LOOP_Z),
                  s3d.at(s3d.box("loop_h", 400, BAR_W, BAR_H),
                         x=s * face, z=LOOP_Z + LOOP_H / 2 - BAR_H / 2),
                  s3d.at(s3d.box("loop_v", 100, 400, LOOP_H), y=s * face, z=LOOP_Z),
                  s3d.at(s3d.box("loop_h", BAR_W, 400, BAR_H),
                         y=s * face, z=LOOP_Z + LOOP_H / 2 - BAR_H / 2)]
    body = s3d.cut(body, *tools)
    crown = None
    edges = [((+562.5, d / 2 - 150), "x"), ((-562.5, d / 2 - 150), "x"),
             ((+562.5, -(d / 2 - 150)), "x"), ((-562.5, -(d / 2 - 150)), "x"),
             ((w / 2 - 150, +562.5), "y"), ((w / 2 - 150, -562.5), "y"),
             ((-(w / 2 - 150), +562.5), "y"), ((-(w / 2 - 150), -562.5), "y")]
    for (a, b), axis in edges:
        if axis == "x":
            m = s3d.material(s3d.at(s3d.box("merlon", M, 300, MH), x=a, y=b), *STONE_D)
        else:
            m = s3d.material(s3d.at(s3d.box("merlon", 300, M, MH), x=a, y=b), *STONE_D)
        m = s3d.at(m, z=BODY)
        crown = m if crown is None else s3d.join(crown, m)
    return s3d.group("tower_corner", body, crown)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/tower_corner_1500x4500.glb")
