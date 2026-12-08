"""Side-by-side competitive dual-column high striker with twin levers and bells."""
import sand3d as s3d

WIDTH = 1750
DEPTH = 1450
HEIGHT = 3800

BLUE = ("painted_metal", "#265898")
STEEL = ("steel", "#343A40")
CHROME = ("chrome", "#D0D7DE")
BRASS = ("brass", "#D8A84E")
RED = ("painted_metal", "#C9342C")


def build():
    parts = []
    # Shared wide base plate at z=0
    base = s3d.at(s3d.material(s3d.box("striker_base_plate", WIDTH, DEPTH, 120), *STEEL), z=0)
    parts.append(base)

    with s3d.facets(12):
        for side, cx in [("left", -420), ("right", 420)]:
            # Twin vertical columns
            col = s3d.at(s3d.material(s3d.box(f"striker_column_{side}", 220, 220, 3200), *BLUE), x=cx, z=120)
            parts.append(col)

            # Independent lever pad at z=120..220
            lever = s3d.at(s3d.material(s3d.box(f"striker_lever_{side}", 260, 320, 100), *RED), x=cx, y=-320, z=120)
            parts.append(lever)

            # Top bell at z=3320..3620 (d=360)
            bell = s3d.at(s3d.material(s3d.cone(f"striker_bell_{side}", 360, 300, d2=120), *BRASS), x=cx, z=3320)
            parts.append(bell)

            # Striker puck resting on top of bell at z=3620..3800 (d=240)
            puck = s3d.at(s3d.material(s3d.cylinder(f"striker_puck_{side}", 240, 180), *CHROME), x=cx, z=3620)
            parts.append(puck)

    return s3d.assembly("ev_high_striker_twin_lane_striker", *parts)
