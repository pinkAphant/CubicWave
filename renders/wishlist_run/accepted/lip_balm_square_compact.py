"""lip_balm_square_compact — 44x44x16 mm flip-top square pocket lip balm compact.

`plastic` (#32363E) shell with a rear pin hinge (`s3d.joint('balm_compact_hinge', ...)`,
revolute X, range (0, 100)), inner `chrome` (#DCE0E6) mirror and a pink balm pan.
Seated flush at z=0.
"""
import sand3d as s3d

WIDTH = 44
DEPTH = 44
HEIGHT = 16
WALL = 3
FLOOR = 3

SLATE = ("plastic", "#32363E")
CHROME = ("chrome", "#DCE0E6")
BALM = ("plastic", "#E87A90")


def build():
    base = s3d.material(s3d.box("compact_base", WIDTH, DEPTH, HEIGHT - 3), *SLATE)
    base = s3d.at(base, z=0)
    base = s3d.shell(base, WALL, open="+Z")

    balm = s3d.material(s3d.box("balm_pan", 24, 24, 6), *BALM)
    balm = s3d.at(balm, z=FLOOR)

    lid = s3d.material(s3d.box("compact_lid", WIDTH, DEPTH, 3), *SLATE)
    lid = s3d.at(lid, z=HEIGHT - 3)
    lid = s3d.chamfer(lid, 1)

    mirror = s3d.material(s3d.box("chrome_mirror", 30, 30, 1), *CHROME)
    mirror = s3d.at(mirror, z=HEIGHT - 4)

    lid_group = s3d.group("compact_lid_group", lid, mirror)
    s3d.joint("balm_compact_hinge", lid_group, on=s3d.bbox(base, "+Y+Z"),
              kind="revolute", axis="X", range=(0, 100))

    return s3d.assembly("lip_balm_square_compact", base, balm, lid_group)
