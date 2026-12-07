"""Classic rustic timber single-seater outhouse (1320x1460x2450 mm): pine skid
base, plank walls with a real walk-in doorway, hinged plank door with a genuine
through-cut crescent moon, bench box with circular seat opening and hinged birch
lid, toilet-paper peg, sloped corrugated steel roof and rear vent pipe."""
import sand3d as s3d

PINE = ("pine", "#B08D57")
BIRCH = ("birch", "#D9C49A")
WALNUT = ("walnut", "#5E3A20")
STEEL = ("steel", "#8A9096")
BRASS = ("brass", "#C9963B")

W, D = 1320, 1460
BASE_H = 140
WALL_T, WALL_H = 50, 2000
WALL_Z = BASE_H
DOOR_W, DOOR_H = 740, 1920


def build():
    parts = []

    skid = s3d.at(s3d.box("skid_base", W, D, BASE_H), z=0)
    parts.append(s3d.material(skid, *PINE))

    wall_top = WALL_Z + WALL_H
    back = s3d.at(s3d.box("back_wall", W, WALL_T, WALL_H), y=D / 2 - WALL_T / 2, z=WALL_Z)
    parts.append(s3d.material(back, *PINE))
    for side, sx in [("left", -1), ("right", 1)]:
        wall = s3d.at(s3d.box(f"{side}_wall", WALL_T, D - 2 * WALL_T, WALL_H),
                      x=sx * (W / 2 - WALL_T / 2), z=WALL_Z)
        parts.append(s3d.material(wall, *PINE))

    # front wall: two jambs + lintel framing the 740x1920 doorway
    jamb_w = (W - DOOR_W) // 2
    jamb_l = s3d.at(s3d.box("front_jamb_left", jamb_w, WALL_T, WALL_H),
                    x=-(W / 2 - jamb_w / 2), y=-(D / 2 - WALL_T / 2), z=WALL_Z)
    parts.append(s3d.material(jamb_l, *PINE))
    jamb_r = s3d.at(s3d.box("front_jamb_right", jamb_w, WALL_T, WALL_H),
                    x=W / 2 - jamb_w / 2, y=-(D / 2 - WALL_T / 2), z=WALL_Z)
    parts.append(s3d.material(jamb_r, *PINE))
    lintel = s3d.at(s3d.box("front_lintel", DOOR_W, WALL_T, WALL_H - DOOR_H),
                    x=0, y=-(D / 2 - WALL_T / 2), z=WALL_Z + DOOR_H)
    parts.append(s3d.material(lintel, *PINE))

    # hinged plank door with a genuine crescent-moon through-cut
    door = s3d.at(s3d.box("outhouse_door", DOOR_W - 20, 45, DOOR_H - 20),
                  x=0, y=-690, z=WALL_Z + 10)
    moon = s3d.cut(s3d.extrude("moon_disc", s3d.circle(240), 160),
                   s3d.at(s3d.extrude("moon_bite", s3d.circle(200), 200), x=70, z=-20))
    door = s3d.cut(door, s3d.at(moon, rx=-90, x=-80, y=-750, z=1360))
    door = s3d.material(door, *PINE)
    latch = s3d.at(s3d.box("brass_latch", 30, 24, 120),
                   x=DOOR_W / 2 - 60, y=-718, z=WALL_Z + 950)
    latch = s3d.material(latch, *BRASS)
    door_leaf = s3d.group("outhouse_door_leaf", door, latch)
    s3d.joint("outhouse_door_hinge", door_leaf, on=s3d.bbox(jamb_l, "+X"),
              kind="revolute", axis="Z", range=(0, 115))

    # rear bench box with circular seat opening
    bench = s3d.at(s3d.box("bench_box", W - 2 * WALL_T, 480, 460),
                   y=D / 2 - WALL_T - 240, z=BASE_H)
    bench = s3d.hole(bench, 280, on=(0, D / 2 - WALL_T - 240), depth=460)
    bench = s3d.material(bench, *PINE)
    parts.append(bench)

    lid = s3d.at(s3d.cylinder("seat_lid", 360, 25), y=D / 2 - WALL_T - 240, z=BASE_H + 460)
    lid = s3d.material(lid, *BIRCH)
    s3d.joint("seat_lid_hinge", lid, on=s3d.bbox(bench, "+Y+Z"),
              kind="revolute", axis="X", range=(0, 100))

    peg = s3d.at(s3d.cylinder("paper_peg", 30, 120), ry=90,
                 x=-640, y=200, z=1050)
    peg = s3d.material(peg, *WALNUT)
    parts.append(peg)

    # mono-slope corrugated steel shed roof rising to the back edge
    roof = s3d.loft("steel_roof",
                    s3d.at(s3d.rect(W, D), z=WALL_Z + WALL_H),
                    s3d.at(s3d.rect(W, 60), y=D / 2 - 30, z=2450))
    roof = s3d.material(roof, *STEEL)
    parts.append(roof)

    with s3d.facets(8):
        vent = s3d.cylinder("rear_vent_pipe", 90, 1850)
    vent = s3d.at(vent, x=300, y=D / 2 - 140, z=600)
    vent = s3d.material(vent, *STEEL)
    parts.append(vent)

    return s3d.assembly("mon_outhouse_timber_crescent", *parts, door_leaf, lid)
