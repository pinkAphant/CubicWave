"""Pastel ceramic tray of sugar-coated marshmallow chicks."""
import sand3d as s3d

WIDTH = 220
DEPTH = 160
HEIGHT = 55
TRAY_H = 18
CHICK_H = 37

TRAY = ("ceramic", "#faf7f2")
CHICK_COLORS = ("#fde047", "#f472b6", "#38bdf8")


def build():
    with s3d.facets(8):
        tray_outer = s3d.extrude("oval_ceramic_dish", s3d.ellipse(WIDTH, DEPTH), TRAY_H)
        tray_cavity = s3d.at(s3d.extrude("dish_cavity", s3d.ellipse(WIDTH - 24, DEPTH - 24), 12), z=8)
        tray = s3d.material(s3d.cut(tray_outer, tray_cavity), *TRAY)

    parts = [tray]
    with s3d.facets(8):
        for i, (x, y) in enumerate(((-60, -30), (0, -35), (60, -30), (-60, 30), (0, 35), (60, 30))):
            color = CHICK_COLORS[i % len(CHICK_COLORS)]
            chick = s3d.material(s3d.at(s3d.sphere(f"marshmallow_chick_{i}", 42), x=x, y=y, z=12), "plastic", color)
            parts.append(chick)

    return s3d.assembly("easter_peeps_marshmallow_tray", *parts)
