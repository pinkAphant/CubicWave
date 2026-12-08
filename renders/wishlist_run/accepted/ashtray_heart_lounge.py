"""Glossy ceramic heart-shaped retro lounge ashtray with twin notched rests and gold-leaf rim."""
import sand3d as s3d

WIDTH = 132
DEPTH = 126
HEIGHT = 36

HEART_PINK = ("ceramic", "#C92A7A")
GOLD = ("brass", "#E5B83B")


def build():
    # Heart outline (132 x 126) extruded to z=36
    heart_pts = [
        (0, -63),
        (-48, -18),
        (-66, 22),
        (-52, 54),
        (-24, 60),
        (0, 32),
        (24, 60),
        (52, 54),
        (66, 22),
        (48, -18),
    ]
    heart_body = s3d.at(
        s3d.material(s3d.extrude("heart_ashtray_body", s3d.poly(heart_pts), HEIGHT), *HEART_PINK),
        z=0,
    )

    # Twin notched cigarette rests carved into the top surface
    rest_l = s3d.at(s3d.box("rest_notch_l", 14, 44, 14), x=-26, y=-4, z=24)
    rest_r = s3d.at(s3d.box("rest_notch_r", 14, 44, 14), x=26, y=-4, z=24)
    heart_body = s3d.cut(heart_body, rest_l, rest_r)

    # Gold-leaf rim trim along the top edge
    rim_outer = s3d.at(s3d.extrude("gold_rim_outer", s3d.poly(heart_pts), 4), z=32)
    rim_inner_pts = [(int(x * 0.88), int(y * 0.88)) for x, y in heart_pts]
    rim_inner = s3d.at(s3d.extrude("gold_rim_inner", s3d.poly(rim_inner_pts), 8), z=30)
    gold_rim = s3d.material(s3d.cut(rim_outer, rim_inner), *GOLD)

    return s3d.assembly("ashtray_heart_lounge", heart_body, gold_rim)
