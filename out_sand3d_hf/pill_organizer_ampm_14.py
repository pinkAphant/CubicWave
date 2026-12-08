"""Fourteen-slot AM/PM double-row pill organizer, 185 x 86 x 30 mm."""
import sand3d as s3d

WIDTH = 185
DEPTH = 86
HEIGHT = 30
WALL_T = 8
TRAY_H = 22
LID_H = 8

TRAY = ("plastic", "#E4E8EE")
MORNING = ("painted_metal", "#F2C14E")
EVENING = ("painted_metal", "#38528C")


def build():
    tray = s3d.at(
        s3d.material(s3d.shell(s3d.box("fourteen_slot_open_tray", WIDTH, DEPTH, TRAY_H), WALL_T, open="+Z"), *TRAY),
        z=0,
    )
    parts = [tray]
    lid_profile = s3d.poly([
        (-11, 18), (11, 18), (11, -14), (5, -14),
        (5, -22), (-5, -22), (-5, -14), (-11, -14),
    ])
    for row, (label, material) in enumerate((("sun", MORNING), ("moon", EVENING))):
        for day in range(7):
            lid = s3d.at(
                s3d.material(s3d.extrude(f"{label}_lid_day_{day + 1}", lid_profile, LID_H), *material),
                x=-75 + day * 25,
                y=-21 + row * 42,
                z=TRAY_H,
            )
            parts.append(lid)
    return s3d.assembly("pill_organizer_ampm_14", *parts)
