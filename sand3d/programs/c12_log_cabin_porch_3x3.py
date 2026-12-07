"""C12 log cabin with front porch, 3x3 m cell: notched pine log body (3.0 x 1.8 m),
gabled bark roof, walnut posts and beam carrying a shed roof over a 1.2 m deep porch."""
import math

import sand3d as s3d

CELL = 3000
SLAB_H = 200
LOG_D = 240
COURSES = 10
WALL_TOP = SLAB_H + COURSES * LOG_D          # 2600
XWALL_C = 780        # front/back wall centrelines (body depth 1.8 m)
YWALL_C = 1280       # side wall centrelines
X_LONG, X_SHORT = 2800, 2320
Y_SHORT, Y_LONG = 1320, 2040
RUN, RISE, SLOPE = 900, 675, 1125            # 3-4-5 pitch over the 1.8 m body
RIDGE_Z = WALL_TOP + RISE                    # 3275
DOOR_W, DOOR_H = 900, 2000
WIN_W, WIN_H, WIN_Z = 800, 800, 1200
POST = 160
PORCH_Y = -1400
BEAM_TOP = 2500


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
        front.append(log_x(f"front_log_{k:02d}", X_LONG if even else X_SHORT, 0, -XWALL_C, z))
        back.append(log_x(f"back_log_{k:02d}", X_LONG if even else X_SHORT, 0, XWALL_C, z))
        left.append(log_y(f"left_log_{k:02d}", Y_SHORT if even else Y_LONG, -YWALL_C, 0, z))
        right.append(log_y(f"right_log_{k:02d}", Y_SHORT if even else Y_LONG, YWALL_C, 0, z))

    for k, log in enumerate(front):
        if SLAB_H + k * LOG_D < SLAB_H + DOOR_H:
            front[k] = s3d.cut(log, cut_box(f"door_tool_{k:02d}", DOOR_W, LOG_D + 400, DOOR_H, 0, -XWALL_C, SLAB_H))
    for side, logs, x in (("left", left, -YWALL_C), ("right", right, YWALL_C)):
        for k, log in enumerate(logs):
            z = SLAB_H + k * LOG_D
            if z < WIN_Z + WIN_H and z + LOG_D > WIN_Z:
                logs[k] = s3d.cut(log, cut_box(f"{side}_win_tool_{k:02d}", LOG_D + 400, WIN_W, WIN_H, x, 0, WIN_Z))
        pane = s3d.material(s3d.box(f"{side}_window_glass", 20, WIN_W + 20, WIN_H + 20), "glass")
        parts.append(s3d.at(pane, x=x, y=0, z=WIN_Z - 10))

    # gable logs over the 1.8 m body, following the roof line
    for k in range(2):
        z = WALL_TOP + k * LOG_D
        half = RUN * (1 - (z + LOG_D - WALL_TOP) / RISE)
        length = int(2 * half) // 2 * 2
        for side, x in (("left", -YWALL_C), ("right", YWALL_C)):
            parts.append(log_y(f"{side}_gable_log_{k:02d}", length, x, 0, z))

    pitch = math.degrees(math.atan2(RISE, RUN))
    for side, sy, rx in (("north", -1, pitch), ("south", 1, -pitch)):
        panel = s3d.material(s3d.box(f"roof_panel_{side}", CELL, SLOPE, 80), "bark")
        parts.append(s3d.at(panel, y=sy * RUN / 2, z=RIDGE_Z - RISE / 2, rx=rx))
    with s3d.facets(8):
        ridge = s3d.material(s3d.cylinder("ridge_beam", 200, CELL), "walnut")
        parts.append(s3d.at(ridge, ry=90, x=-CELL / 2, y=0, z=RIDGE_Z))

    # porch: four walnut posts under a beam, shed roof from the front wall top to the beam
    for i, x in enumerate((-1400, -467, 467, 1400)):
        post = s3d.material(s3d.box(f"porch_post_{i}", POST, POST, BEAM_TOP - POST - SLAB_H), "walnut")
        parts.append(s3d.at(post, x=x, y=PORCH_Y, z=SLAB_H))
    beam = s3d.material(s3d.box("porch_beam", CELL, POST, POST), "walnut")
    parts.append(s3d.at(beam, y=PORCH_Y, z=BEAM_TOP - POST))
    shed_drop, shed_run = 100, 600
    shed_len = int(math.hypot(shed_run, shed_drop)) // 2 * 2  # 608
    shed = s3d.material(s3d.box("porch_roof", CELL, shed_len, 80), "bark")
    parts.append(s3d.at(shed, y=-1187, z=BEAM_TOP + 33, rx=math.degrees(math.atan2(shed_drop, shed_run))))

    leaf = s3d.material(s3d.box("door_leaf", DOOR_W - 20, 60, DOOR_H - 20), "oak")
    parts.append(s3d.at(leaf, x=0, y=-XWALL_C, z=SLAB_H + 10))

    parts.extend(front + back + left + right)
    return s3d.assembly("c12_log_cabin_porch_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_log_cabin_porch_3x3.glb")
