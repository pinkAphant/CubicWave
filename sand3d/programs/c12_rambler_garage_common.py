"""Matched contemporary overhead garage fronts."""
import sand3d as s3d
from c12_rambler_common import box, wall_frame

PINE = ("pine", "#d6d1c6")
BIRCH = ("birch", "#f4f0e8")
STEEL = ("steel", "#7d858c")
GLASS = ("glass", "#b6d4e4")
RUBBER = ("rubber", "#222428")
ROCK = ("rock", "#7c7972")


def build_garage(name, double):
    w = 6000 if double else 3000
    opening = 4880 if double else 2450
    paint = ("painted_metal", "#3c4248" if double else "#eceee9")
    parts = wall_frame(name, w, 240, 3000, opening, 2150, PINE, BIRCH)
    side = (w - opening) / 2
    for sign in (-1, 1):
        parts.append(box("rock_plinth", side, 240, 500, ROCK, x=sign * (opening + side) / 2))
        parts.append(box("vertical_track", 50, 50, 2140, STEEL, x=sign * (opening / 2 - 40), y=70, z=10))
    sections = []
    for i in range(4):
        z = 20 + i * 520
        sections.append(box(f"door_section_{i}", opening - 80, 60, 510, paint, y=-40, z=z))
        if i == 3:
            for j in range(6 if double else 4):
                count = 6 if double else 4
                lite_w = 600 if double else 420
                x = (j - (count - 1) / 2) * (lite_w + 100)
                sections.append(box("frosted_lite", lite_w, 20, 280, GLASS, x=x, y=-76, z=z + 100, opacity=0.5))
    sections.append(box("bottom_weatherstrip", opening - 80, 60, 20, RUBBER, y=-40))
    leaf = s3d.group("garage_door_leaf", *sections)
    s3d.joint("garage_double_raise" if double else "garage_single_raise", leaf,
              on=s3d.bbox(parts[2], "-Z"), kind="prismatic", axis="Z", range=(0, 2050))
    return s3d.assembly(name, *parts, leaf)


META_DOUBLE = {"mass_kg": {"garage_double_raise": 110.0}}
META_SINGLE = {"mass_kg": {"garage_single_raise": 65.0}}
