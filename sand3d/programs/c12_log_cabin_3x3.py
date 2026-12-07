"""C12 log cabin, 3x3 m cell: notched pine log walls on a concrete slab, cut door and
windows with glass, stacked gable logs, 3-4-5 pitched bark roof with ridge beam, rock chimney."""
import sand3d as s3d

CELL = 3000          # C12 cell edge, mm
SLAB_H = 200         # floor slab thickness (C12 convention)
LOG_D = 240         # log diameter (12-sided)
COURSES = 10         # log courses -> wall top = SLAB_H + COURSES * LOG_D
WALL_TOP = SLAB_H + COURSES * LOG_D   # 2600
WALL_C = 1280        # wall centreline offset from origin (outer face at 1400)
LONG = 2800          # long log: protrudes past the corner (notch)
SHORT = 2320         # short log: fits between the long logs' inner faces
RISE = 1080          # roof rise over RUN (3-4-5 pitch)
RUN = 1440
SLOPE = 1800         # hypotenuse of RISE/RUN
RIDGE_Z = WALL_TOP + RISE            # 3680
DOOR_W, DOOR_H = 900, 2000
WIN_W, WIN_H, WIN_Z = 800, 800, 1200

PINE = "pine"
WALNUT = "walnut"


def log_x(name, length, x, y, z):
    """Horizontal log running along X, base at z, centred on x."""
    log = s3d.material(s3d.extrude(name, s3d.polygon(12, LOG_D), length), PINE)
    return s3d.at(log, ry=90, x=x - length / 2, y=y, z=z)


def log_y(name, length, x, y, z):
    """Horizontal log running along Y, base at z, centred on y."""
    log = s3d.material(s3d.extrude(name, s3d.polygon(12, LOG_D), length), PINE)
    return s3d.at(log, ry=90, rz=90, x=x, y=y - length / 2, z=z)


def cut_box(name, w, d, h, x, y, z):
    return s3d.at(s3d.box(name, w, d, h), x=x, y=y, z=z)


def build():
    parts = []
    slab = s3d.material(s3d.box("foundation_slab", CELL, CELL, SLAB_H), "concrete")
    s3d.at(slab, z=0)
    parts.append(slab)

    front, back, left, right = [], [], [], []
    for k in range(COURSES):
        z = SLAB_H + k * LOG_D
        even = k % 2 == 0
        # long logs run along X on even courses, along Y on odd courses -> notched corners
        front.append(log_x(f"front_log_{k:02d}", LONG if even else SHORT, 0, -WALL_C, z))
        back.append(log_x(f"back_log_{k:02d}", LONG if even else SHORT, 0, WALL_C, z))
        left.append(log_y(f"left_log_{k:02d}", SHORT if even else LONG, -WALL_C, 0, z))
        right.append(log_y(f"right_log_{k:02d}", SHORT if even else LONG, WALL_C, 0, z))

    # door opening in the front wall, from slab top to 2.0 m
    door_top = SLAB_H + DOOR_H
    for k, log in enumerate(front):
        z = SLAB_H + k * LOG_D
        if z < door_top:
            front[k] = s3d.cut(log, cut_box(f"door_tool_{k:02d}", DOOR_W, LOG_D + 400, DOOR_H, 0, -WALL_C, SLAB_H))
    # one window per side wall, one wide window at the back
    for side, logs, x in (("left", left, -WALL_C), ("right", right, WALL_C)):
        for k, log in enumerate(logs):
            z = SLAB_H + k * LOG_D
            if z < WIN_Z + WIN_H and z + LOG_D > WIN_Z:
                logs[k] = s3d.cut(log, cut_box(f"{side}_win_tool_{k:02d}", LOG_D + 400, WIN_W, WIN_H, x, 0, WIN_Z))
        pane = s3d.material(s3d.box(f"{side}_window_glass", 20, WIN_W + 20, WIN_H + 20), "glass")
        parts.append(s3d.at(pane, x=x, y=0, z=WIN_Z - 10))
    for k, log in enumerate(back):
        z = SLAB_H + k * LOG_D
        if z < WIN_Z + WIN_H and z + LOG_D > WIN_Z:
            back[k] = s3d.cut(log, cut_box(f"back_win_tool_{k:02d}", 1200, LOG_D + 400, WIN_H, 0, WALL_C, WIN_Z))
    back_pane = s3d.material(s3d.box("back_window_glass", 1220, 20, WIN_H + 20), "glass")
    parts.append(s3d.at(back_pane, x=0, y=WALL_C, z=WIN_Z - 10))

    # gable logs on the side walls, shortened to follow the 3-4-5 roof line
    for k in range(4):
        z = WALL_TOP + k * LOG_D
        half = RUN * (1 - (z + LOG_D - WALL_TOP) / RISE)
        length = int(2 * half) // 2 * 2
        for side, x in (("left", -WALL_C), ("right", WALL_C)):
            parts.append(log_y(f"{side}_gable_log_{k:02d}", length, x, 0, z))

    # roof: two pitched panels meeting at the ridge (pivot on the ridge line)
    pitch = 36.87  # atan(RISE / RUN)
    for side, sy, rx in (("north", -1, pitch), ("south", 1, -pitch)):
        panel = s3d.material(s3d.box(f"roof_panel_{side}", CELL, SLOPE, 80), "bark")
        parts.append(s3d.at(panel, y=sy * RUN / 2, z=RIDGE_Z - RISE / 2, rx=rx))
    with s3d.facets(8):
        ridge = s3d.material(s3d.cylinder("ridge_beam", 200, CELL), WALNUT)
        parts.append(s3d.at(ridge, ry=90, x=-CELL / 2, y=0, z=RIDGE_Z))

    # door leaf resting on the slab, brass knob on the outside face
    leaf = s3d.material(s3d.box("door_leaf", DOOR_W - 20, 60, DOOR_H - 20), "oak")
    parts.append(s3d.at(leaf, x=0, y=-WALL_C, z=SLAB_H + 10))
    with s3d.facets(8):
        knob = s3d.material(s3d.cylinder("door_knob", 60, 60), "brass")
        parts.append(s3d.at(knob, x=DOOR_W / 2 - 120, y=-WALL_C - 50, z=1100, rx=90))

    # rock chimney straddling the back wall, rising through the south roof panel
    chimney = s3d.material(s3d.box("chimney", 600, 600, 3600), "rock")
    parts.append(s3d.at(chimney, x=1000, y=1200, z=SLAB_H))

    parts.extend(front + back + left + right)
    return s3d.assembly("c12_log_cabin_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_log_cabin_3x3.glb")
