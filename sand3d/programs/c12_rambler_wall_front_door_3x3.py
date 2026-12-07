"""Contemporary rambler entrance wall with twin sidelights."""
import sand3d as s3d
from c12_rambler_common import box, wall_frame, framed_leaf

PINE = ("pine", "#95a193")
BIRCH = ("birch", "#f2efe8")
GLASS = ("glass", "#9cd0ec")
WALNUT = ("walnut", "#6b4528")
BRASS = ("brass", "#d8a84e")
ALUMINIUM = ("aluminium", "#aeb5bc")
PIECE_META = {"mass_kg": {"rambler_front_door_hinge": 46.0}}


def build():
    parts = wall_frame("front_entry", 3000, 240, 3000, 1560, 2150, PINE, BIRCH)
    parts.append(box("threshold", 1000, 140, 30, ALUMINIUM))
    for sign in (-1, 1):
        parts.append(box("vertical_sidelight", 272, 20, 1842, GLASS, x=sign * 640, z=154, opacity=0.48))
        for dx in (-140, 140):
            parts.append(box("sidelight_frame", 40, 80, 1850, BIRCH, x=sign * 640 + dx, z=150))
    jamb = box("front_door_left_jamb", 80, 140, 2150, BIRCH, x=-540)
    parts.extend((jamb, box("front_door_right_jamb", 80, 140, 2150, BIRCH, x=540)))
    door = framed_leaf("rambler_front_door", 980, 2110, WALNUT, GLASS, z=30, lites=3)
    pull = box("front_door_lever", 180, 40, 35, BRASS, x=330, y=-55, z=1050)
    leaf = s3d.group("rambler_front_entry_door", door, pull)
    s3d.joint("rambler_front_door_hinge", leaf, on=s3d.bbox(jamb, "+X-Z"), axis="Z", range=(0, 105))
    parts.append(leaf)
    return s3d.assembly("c12_rambler_wall_front_door_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_rambler_wall_front_door_3x3.glb")
