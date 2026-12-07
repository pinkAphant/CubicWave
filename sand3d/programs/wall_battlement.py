"""RuneScape-grade battlement wall: 3000 module, crenellated crown, arrow loops.

Body 2550 + cap 75 + merlons 375 = 3000, back on the module. Four merlons
of 375 with 500 crenels: 4*375 + 3*500 = 3000. Cap and merlons run 340 deep,
20 proud of the body each side — the shelf a defender stands behind.

Arrow loops (step 8, first use of the boolean vocabulary): three 100 x 900
vertical slits cut clean through the 300 body with s3d.cut, one under each
crenel, at x = -875 / 0 / +875, z 600..1500. Tools run 400 deep so they poke
out both faces; outer dims are untouched.
"""
import sand3d as s3d

W, H, T = 3000, 3000, 300
M, G, MH = 375, 500, 375  # merlon width, crenel width, merlon height
BODY, CAP = 2550, 75
LOOP_W, LOOP_H, LOOP_Z = 100, 900, 600  # slit width, height, base height
STONE, STONE_D = ("concrete", "#8a8578"), ("concrete", "#7d7568")


def build(w=W, h=H, t=T):
    body = s3d.material(s3d.box("body", w, t, BODY), *STONE)
    loops = [s3d.at(s3d.box("loop", LOOP_W, t + 100, LOOP_H), x=c, z=LOOP_Z)
             for c in (-875, 0, 875)]
    body = s3d.cut(body, *loops)
    crown = s3d.material(s3d.at(s3d.box("cap", w, t + 40, CAP), z=BODY), *STONE_D)
    for c in (-1312.5, -437.5, 437.5, 1312.5):
        merlon = s3d.material(s3d.box("merlon", M, t + 40, MH), *STONE_D)
        crown = s3d.join(crown, s3d.at(merlon, x=c, z=BODY + CAP))
    return s3d.group("wall_battlement", body, crown)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_battlement_3x3.glb")
