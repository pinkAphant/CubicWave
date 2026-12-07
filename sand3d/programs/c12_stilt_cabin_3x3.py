"""C12 stilt log cabin, 3x3 m cell: four pine stilts under a plank deck, notched log walls
with cut door and windows, stacked gable logs, 3-4-5 pitched bark roof, walnut ladder."""
import sand3d as s3d

CELL = 3000
STILT_H = 1000
DECK_H = 200
DECK = 2800
LOG_D = 240
COURSES = 8
DECK_TOP = STILT_H + DECK_H                  # 1200
WALL_TOP = DECK_TOP + COURSES * LOG_D         # 3120
WALL_C = 1280
LONG, SHORT = 2800, 2320
RUN, RISE, SLOPE = 1440, 1080, 1800
RIDGE_Z = WALL_TOP + RISE                     # 4200
DOOR_W, DOOR_H = 900, 1800
WIN_W, WIN_H, WIN_Z = 800, 800, 1800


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
    with s3d.facets(8):
        for i, (x, y) in enumerate(((-1280, -1280), (1280, -1280), (-1280, 1280), (1280, 1280))):
            stilt = s3d.material(s3d.cylinder(f"stilt_{i}", LOG_D, STILT_H), "pine")
            parts.append(s3d.at(stilt, x=x, y=y, z=0))
    deck = s3d.material(s3d.box("plank_deck", DECK, DECK, DECK_H), "walnut")
    parts.append(s3d.at(deck, z=STILT_H))

    front, back, left, right = [], [], [], []
    for k in range(COURSES):
        z = DECK_TOP + k * LOG_D
        even = k % 2 == 0
        front.append(log_x(f"front_log_{k:02d}", LONG if even else SHORT, 0, -WALL_C, z))
        back.append(log_x(f"back_log_{k:02d}", LONG if even else SHORT, 0, WALL_C, z))
        left.append(log_y(f"left_log_{k:02d}", SHORT if even else LONG, -WALL_C, 0, z))
        right.append(log_y(f"right_log_{k:02d}", SHORT if even else LONG, WALL_C, 0, z))
    for k, log in enumerate(front):
        if DECK_TOP + k * LOG_D < DECK_TOP + DOOR_H:
            front[k] = s3d.cut(log, cut_box(f"door_tool_{k:02d}", DOOR_W, LOG_D + 400, DOOR_H, 0, -WALL_C, DECK_TOP))
    for side, logs, x in (("left", left, -WALL_C), ("right", right, WALL_C)):
        for k, log in enumerate(logs):
            z = DECK_TOP + k * LOG_D
            if z < WIN_Z + WIN_H and z + LOG_D > WIN_Z:
                logs[k] = s3d.cut(log, cut_box(f"{side}_win_tool_{k:02d}", LOG_D + 400, WIN_W, WIN_H, x, 0, WIN_Z))
        pane = s3d.material(s3d.box(f"{side}_window_glass", 20, WIN_W + 20, WIN_H + 20), "glass")
        parts.append(s3d.at(pane, x=x, y=0, z=WIN_Z - 10))

    for k in range(4):
        z = WALL_TOP + k * LOG_D
        half = RUN * (1 - (z + LOG_D - WALL_TOP) / RISE)
        length = int(2 * half) // 2 * 2
        for side, x in (("left", -WALL_C), ("right", WALL_C)):
            parts.append(log_y(f"{side}_gable_log_{k:02d}", length, x, 0, z))

    pitch = 36.87
    for side, sy, rx in (("north", -1, pitch), ("south", 1, -pitch)):
        panel = s3d.material(s3d.box(f"roof_panel_{side}", CELL, SLOPE, 80), "bark")
        panel = s3d.at(panel, y=sy * RUN / 2, z=RIDGE_Z - RISE / 2, rx=rx)
        clip = s3d.at(s3d.box(f"roof_clip_{side}", CELL + 200, RUN, 6000), y=sy * RUN / 2, z=0)
        parts.append(s3d.intersect(panel, clip))
    with s3d.facets(8):
        ridge = s3d.material(s3d.cylinder("ridge_beam", 200, CELL), "walnut")
        parts.append(s3d.at(ridge, ry=90, x=-CELL / 2, y=0, z=RIDGE_Z))

    leaf = s3d.material(s3d.box("door_leaf", DOOR_W - 20, 60, DOOR_H - 20), "oak")
    parts.append(s3d.at(leaf, x=0, y=-WALL_C, z=DECK_TOP + 10))

    # ladder on the front edge: two stringers leaning against the deck, four rungs
    for side, x in (("left", -220), ("right", 220)):
        stringer = s3d.material(s3d.box(f"ladder_stringer_{side}", 80, 80, DECK_TOP + 200), "walnut")
        parts.append(s3d.at(stringer, x=x, y=-DECK / 2 - 40, z=0))
    with s3d.facets(8):
        for i, z in enumerate((300, 600, 900, 1200)):
            rung = s3d.material(s3d.cylinder(f"ladder_rung_{i}", 60, 360), "walnut")
            parts.append(s3d.at(rung, ry=90, x=-180, y=-DECK / 2 - 40, z=z))

    parts.extend(front + back + left + right)
    return s3d.assembly("c12_stilt_cabin_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_stilt_cabin_3x3.glb")
