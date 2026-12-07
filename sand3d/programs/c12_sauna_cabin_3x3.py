"""C12 sauna cabin, 3x3 m cell: low notched pine log walls (7 courses), cut plank door,
one small window, single-slope bark shed roof, rock chimney through the roof."""
import math

import sand3d as s3d

CELL = 3000
SLAB_H = 200
LOG_D = 240
COURSES = 7
WALL_TOP = SLAB_H + COURSES * LOG_D        # 1880
WALL_C = 1280
LONG, SHORT = 2800, 2320
ROOF_DROP = 300                            # shed roof: low at the front, high at the back
DOOR_W, DOOR_H = 800, 1600
WIN_W, WIN_H, WIN_Z = 700, 600, 1100


def log_x(name, length, x, y, z):
    log = s3d.material(s3d.extrude(name, s3d.polygon(12, LOG_D), length), "pine")
    return s3d.at(log, ry=90, x=x - length / 2, y=y, z=z)


def log_y(name, length, x, y, z):
    log = s3d.material(s3d.extrude(name, s3d.polygon(12, LOG_D), length), "pine")
    return s3d.at(log, ry=90, rz=90, x=x, y=y - length / 2, z=z)


def cut_box(name, w, d, h, x, y, z):
    return s3d.at(s3d.box(name, w, d, h), x=x, y=y, z=z)


def build():
    parts = []
    slab = s3d.material(s3d.box("foundation_slab", CELL, CELL, SLAB_H), "concrete")
    parts.append(s3d.at(slab, z=0))

    front, back, left, right = [], [], [], []
    for k in range(COURSES):
        z = SLAB_H + k * LOG_D
        even = k % 2 == 0
        front.append(log_x(f"front_log_{k:02d}", LONG if even else SHORT, 0, -WALL_C, z))
        back.append(log_x(f"back_log_{k:02d}", LONG if even else SHORT, 0, WALL_C, z))
        left.append(log_y(f"left_log_{k:02d}", SHORT if even else LONG, -WALL_C, 0, z))
        right.append(log_y(f"right_log_{k:02d}", SHORT if even else LONG, WALL_C, 0, z))
    for k, log in enumerate(front):
        if SLAB_H + k * LOG_D < SLAB_H + DOOR_H:
            front[k] = s3d.cut(log, cut_box(f"door_tool_{k:02d}", DOOR_W, LOG_D + 400, DOOR_H, 0, -WALL_C, SLAB_H))
    for k, log in enumerate(right):
        z = SLAB_H + k * LOG_D
        if z < WIN_Z + WIN_H and z + LOG_D > WIN_Z:
            right[k] = s3d.cut(log, cut_box(f"right_win_tool_{k:02d}", LOG_D + 400, WIN_W, WIN_H, WALL_C, 0, WIN_Z))
    pane = s3d.material(s3d.box("right_window_glass", 20, WIN_W + 20, WIN_H + 20), "glass")
    parts.append(s3d.at(pane, x=WALL_C, y=0, z=WIN_Z - 10))

    # shed roof: bottom face at WALL_TOP over the front wall, ROOF_DROP higher over the back wall
    slope = math.hypot(2 * WALL_C, ROOF_DROP)
    roof = s3d.material(s3d.box("shed_roof", CELL, slope + 200, 80), "bark")
    roof = s3d.at(roof, z=WALL_TOP + ROOF_DROP / 2, rx=math.degrees(math.atan2(ROOF_DROP, 2 * WALL_C)))
    clip = s3d.at(s3d.box("roof_clip", CELL + 200, CELL, 6000), z=0)
    parts.append(s3d.intersect(roof, clip))

    chimney = s3d.material(s3d.box("chimney", 400, 400, 620), "rock")
    parts.append(s3d.at(chimney, x=1000, y=1000, z=WALL_TOP))

    leaf = s3d.material(s3d.box("door_leaf", DOOR_W - 20, 60, DOOR_H - 20), "oak")
    parts.append(s3d.at(leaf, x=0, y=-WALL_C, z=SLAB_H + 10))

    parts.extend(front + back + left + right)
    return s3d.assembly("c12_sauna_cabin_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_sauna_cabin_3x3.glb")
