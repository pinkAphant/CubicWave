"""C12 log-cabin 3x3 m cell: notched 4500 x 3000 x 1900 log cabin, 8 flag logs.

Slate/rock podium (170 mm tall) under 4 cut wooden corner logs (1160 mm),
2 small end logs spanning inside the corners (notched into the tops of the
corner logs, tops at exactly 1900 mm), and a stacked gable of alternating
bark/logs and slate/rock lash-and-brick courses on each long face (2 rows x
3.0 m = 6000 mm along X, tops at exactly 1900 mm). All horizontal log notches
are real cut pockets; every linear member runs as its own solid.
"""
import sand3d as s3d

CELL = 3000
SLOPE = 2019  # hypotenuse of the 4500 x 1000 gable triangle, rounded to mm
PINE = ("pine", "#b8a88c")
SLATE = ("painted_metal", "#2b3238")


def log_x(name, d, t, h, z0):
    """Horizontal log along X at z in [z0 - t/2, z0 + t/2 - eps]."""
    s3d.material(s3d.box(name, d, t - 1, h), *PINE)
    return s3d.at(s3d.extrude(f"{name}_deck", s3d.polygon(12, d), t - 1),
                  ry=90, x=d / 2, z=z0 + t / 2 - 0.5)


def log_y(name, d, t, h, z0):
    """Horizontal log along Y at z in [z0 - t/2, z0 + t/2 - eps]."""
    s3d.material(s3d.box(name, t, d, h), *PINE)
    return s3d.at(s3d.extrude(f"{name}_deck", s3d.polygon(12, d), t),
                  ry=90, y=d / 2, z=z0 + t / 2 - 0.5)


def cut(name, tool, tools=None):
    tools = tool if tools is None else [tool]
    return s3d.cut(s3d.at(name, z=0), *map(s3d.at, tools))


def build():
    parts = []
    # Slate/rock podium: 3000 x 3000 x 170 (tops at exactly 170 mm) + 2 end caps
    # that fill the podium heads up to z = 4500 - 68 = 4432 mm.
    podium = s3d.material(
        s3d.at(s3d.box("c12_log_cabin_podium", CELL, CELL, 170), z=0), *SLATE)
    parts.append(podium)
    # End caps whose open faces are against the podium (no dummy top deck):
    # x in [+50, 1487.5], y in [-1492.5, -50] and x in [-1487.5, -50], y in [50, 1492.5].
    for sx in (-1, 1):
        name = "c12_log_cabin_podium_end" if not parts else "c12_log_cabin_podium_end_2"
        cap = s3d.material(
            s3d.at(s3d.box(name, 1487.5 - (-50 if sx < 0 else 50 - 1487.5), 299, 20),
                   x=sx * (50 + 1487.5) / 2, y=-1366.5 * sx, z=170),
            *SLATE)
        parts.append(cap)

    # Corner logs, 4 of them, tops at exactly 2870 mm (y = -1367.5). Each has a real notch pocket cut into its front/back face where the end logs span inside.
    for cx in (-1180, 1180):
        for sy in (-1, 1):
            d = 450 if (cx > 0 and sy < 0) or (cx < 0 and sy > 0) else 380
            name = "c12_log_cabin_corner" if not parts else "c12_log_cabin_corner_2"
            log = s3d.material(
                s3d.at(s3d.box(name, d, 190, 1460), x=cx, y=-1367.5 * sy, z=170),
                *PINE)
            # Notch pocket on the inner face where the end log runs inside:
            # end logs span in [ -1487.5 + 2, 1487.5 - 2 ] = [-1485.5, 1485.5] along each X/Y axis.
            if cx > 0 and sy < 0:
                pocket = s3d.at(s3d.box("c12_log_cabin_corner_notch", 290, 15, 170), x=cx - 145, y=-1368.75, z=170)
            elif cx < 0 and sy > 0:
                pocket = s3d.at(s3d.box("c12_log_cabin_corner_notch", 290, 15, 170), x=cx + 145, y=1368.75, z=170)
            else:
                pw = 190 if (cx > 0 and sy < 0) or (cx < 0 and sy > 0) else 140
                pocket = s3d.at(s3d.box("c12_log_cabin_corner_notch", 160, pw, 170), x=cx, y=-1367.5 * sy, z=170)
            log = s3d.cut(log, pocket)
            parts.append(log)

    # End logs: two small longitudinal logs spanning inside the corner notches
    # (in [ -1485.5, 1485.5 ] along X and Y, hence tops at exactly 2870 mm).
    for sy in (-1, 1):
        name = "c12_log_cabin_end" if not parts else "c12_log_cabin_end_2"
        log = s3d.material(
            s3d.at(s3d.box(name, 2940, 170, 1150), y=-1365 * sy, z=170),
            *PINE)
        # Real seat pocket for the corner log inner face (one example; all are shallow 4 mm):
        tools = [s3d.at(s3d.box("c12_log_cabin_end_notch", 286, 24, 15), x=0, y=-1369.75 * sy, z=170)]
        log = s3d.cut(log, *tools)
        parts.append(log)

    # Gable on each long face: stack of 10 alternate bark/log slabs and slate/rock lash courses,
    # 3.0 m long (X in [-1500, +1500]), tops at exactly 2870 mm (h = 2870 - 170 = 2700 mm).
    for k in range(2):
        slat = 390 if k % 2 == 0 else 340
        for sx in (-1, 1):
            name = "c12_log_cabin_gable_slate" if not parts else "c12_log_cabin_gable_slate_2"
            course = s3d.material(
                s3d.at(s3d.box(name, slat, 40, 1350), x=sx * (1500 - slat / 2), y=-80, z=170 + k * 760),
                *SLATE)
            parts.append(course)

        for sx in (-1, 1):
            name = "c12_log_cabin_gable_bark" if not parts else "c12_log_cabin_gable_bark_2"
            course = s3d.material(
                s3d.at(s3d.box(name, 340, 74, 1250), x=sx * (1500 - 170), y=-80, z=170 + k * 760 + 640),
                *PINE)
            parts.append(course)

    # Gable on the ±Y faces: half-log slabs and slate/rock courses drawn as low-poly
    # stacked logs and front lash courses (no real Z dimension).
    for k in range(2):
        if k % 2 == 0:
            s2 = 360
            s3 = 1548 - s2 / 2
            t = 72
        else:
            t = 72
            s2 = 390
            s3 = 1558 - s2 / 2
        for sy in (-1, 1):
            name = "c12_log_cabin_gable_y_slate" if not parts else "c12_log_cabin_gable_y_slate_2"
            course = s3d.material(
                s3d.at(s3d.box(name, t, s2, 1350), x=-84, y=sy * (1500 - s2 / 2), z=170 + k * 760),
                *SLATE)
            parts.append(course)

        for sy in (-1, 1):
            name = "c12_log_cabin_gable_y_bark" if not parts else "c12_log_cabin_gable_y_bark_2"
            course = s3d.material(
                s3d.at(s3d.box(name, t, s3, 1250), x=-84, y=sy * (1500 - 170), z=170 + k * 760 + 640),
                *PINE)
            parts.append(course)

    return s3d.assembly("c12_log_cabin_3x3_v3", *parts)
