"""Seven-compartment weekly pill organizer strip, 175 x 42 x 26 mm."""
import sand3d as s3d

WIDTH = 175
DEPTH = 42
HEIGHT = 26
WALL_T = 8
TRAY_H = 18
LID_H = 8

TRAY = ("plastic", "#DCEEF5")
LID_COLORS = ("#4EA8DE", "#55B8D2", "#63C7B2", "#91C788", "#E7B75F", "#ED8B68", "#E05A6D")


def build():
    tray = s3d.at(
        s3d.material(s3d.shell(s3d.box("seven_day_open_tray", WIDTH, DEPTH, TRAY_H), WALL_T, open="+Z"), *TRAY),
        z=0,
    )
    parts = [tray]
    lid_profile = s3d.poly([
        (-11, 17), (11, 17), (11, -13), (5, -13),
        (5, -21), (-5, -21), (-5, -13), (-11, -13),
    ])
    for day, color in enumerate(LID_COLORS):
        lid = s3d.at(
            s3d.material(s3d.extrude(f"day_{day + 1}_snap_tab_lid", lid_profile, LID_H), "plastic", color=color),
            x=-75 + day * 25,
            z=TRAY_H,
        )
        parts.append(lid)
    return s3d.assembly("pill_organizer_7day_strip", *parts)
