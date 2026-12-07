"""Fae mushroom-house door: 1100 x 1600 round-top plank leaf in a corbelled arch.

The round top is built the house's own way — 100 mm staircase courses quantised
to whole millimetres (gate_arch's trick), 4 mm of air between leaf and frame.
Five hand-cut planks with alternating depth, two hammered ledges, one brass
knob. Leaf swings on the left post's inner face, quarter turns only.
"""
import math

import sand3d as s3d

OW, OH, SPRING, R = 1100, 1600, 1050, 550          # opening, apex, spring line, arch radius
FW, FT, FRAME_H = 1400, 200, 1750
LEAF_T, COURSE, MARGIN = 60, 100, 4
WOOD = ("walnut", "#8A5A33")
OAK = ("oak", "#A9713F")
BRASS = ("brass", "#D8A84E")


def leaf():
    """Five planks + stepped round top + two ledges + knob; one named part."""
    part = None
    pw = OW / 5                                    # 220
    for i in range(5):
        xi = -OW / 2 + pw * (i + 0.5)              # -440, -220, 0, 220, 440
        top = round(SPRING + math.sqrt(max(0.0, R * R - xi * xi)))  # 1380,1554,1600,1554,1380
        plank = s3d.at(s3d.box("plank", pw, LEAF_T - 8, top),
                       x=xi, y=(4 if i % 2 else -4))
        part = plank if part is None else s3d.join(part, plank)
    for j in range(5):                             # stepped round top, 2 mm shy of the circle
        zc = SPRING + COURSE * (j + 0.5) - SPRING  # offset from the arch centre
        hw = round(math.sqrt(max(0.0, R * R - zc * zc))) - 2
        course = s3d.at(s3d.box("leaf_course", 2 * hw, LEAF_T, COURSE),
                        z=SPRING + j * COURSE)
        part = s3d.join(part, course)
    for zc in (400, 850):                          # ledges, gently hammered through
        part = s3d.join(part, s3d.at(s3d.box("ledge", OW, 74, 90), z=zc))
    part = s3d.join(part, s3d.at(s3d.box("knob", 40, 68, 40), x=410, y=50, z=900))
    return s3d.at(part, z=0)                       # join rebases the frame; re-seat


def build():
    post_l = s3d.at(s3d.box("post_left", 150, FT, SPRING), x=-(OW / 2 + 75))
    s3d.material(post_l, *OAK)
    post_r = s3d.at(s3d.box("post_right", 150, FT, SPRING), x=+(OW / 2 + 75))
    s3d.material(post_r, *OAK)
    frame = [post_l, post_r]
    for j in range(5):                             # frame courses, 4 mm clear of the leaf
        zc = SPRING + COURSE * (j + 0.5) - SPRING
        hw = round(math.sqrt(max(0.0, R * R - zc * zc))) + MARGIN
        span = FW / 2 - hw
        for sign in (-1, 1):
            c = s3d.at(s3d.box("frame_course", span, FT, COURSE),
                       x=sign * (hw + span / 2), z=SPRING + j * COURSE)
            s3d.material(c, *OAK)
            frame.append(c)
    head = s3d.at(s3d.box("head", FW, FT, FRAME_H - (SPRING + 5 * COURSE)), z=SPRING + 5 * COURSE)
    s3d.material(head, *OAK)
    frame.append(head)
    door = leaf()
    s3d.material(door, *WOOD)
    s3d.joint("leaf_hinge", door, on=s3d.bbox(post_l, "+X-Z"), axis="Z", range=(0, 90))
    return s3d.assembly("c12_fae_door", *frame, door)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_fae_door.glb")
