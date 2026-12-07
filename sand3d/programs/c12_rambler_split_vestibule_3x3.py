"""Split-level entry landing with sidelights and a three-lite walnut door."""
import sand3d as s3d
from c12_rambler_common import box, framed_leaf

CONCRETE = ("concrete", "#90908b")
CERAMIC = ("ceramic", "#b69c84")
PINE = ("pine", "#d7d0c1")
BIRCH = ("birch", "#f2efe8")
GLASS = ("glass", "#9ed0ec")
WALNUT = ("walnut", "#69452c")
BRASS = ("brass", "#d8a84e")
PIECE_META = {"colliderMode": "trimesh", "mass_kg": {"front_entry_door_hinge": 48.0}}


def build():
    parts = [box("entry_landing", 3000, 3000, 200, CONCRETE),
             box("ceramic_finish", 2800, 2800, 20, CERAMIC, z=180),
             box("left_return", 200, 3000, 2800, PINE, x=-1400, z=200),
             box("right_return", 200, 3000, 2800, PINE, x=1400, z=200),
             box("rear_stair_return", 1800, 200, 2800, PINE, x=600, y=1400, z=200),
             box("ceiling", 3000, 3000, 100, BIRCH, z=2900)]
    for sign in (-1, 1):
        parts.append(box("front_outer_pier", 700, 200, 2800, PINE, x=sign * 1150, y=-1400, z=200))
        parts.append(box("fixed_sidelight", 292, 20, 1792, GLASS, x=sign * 650, y=-1400, z=204, opacity=0.48))
        for dx in (-150, 150):
            parts.append(box("sidelight_stile", 40, 100, 1800, BIRCH, x=sign * 650 + dx, y=-1400, z=200))
    parts.append(box("front_header", 1600, 200, 850, PINE, y=-1400, z=2150))
    jamb = box("entry_left_jamb", 100, 200, 2150, BIRCH, x=-550, y=-1400)
    parts.extend((jamb, box("entry_right_jamb", 100, 200, 2150, BIRCH, x=550, y=-1400)))
    door = framed_leaf("front_door", 980, 2130, WALNUT, GLASS, y=-1400, z=210, lites=3)
    pull = box("entry_handle", 35, 40, 220, BRASS, x=370, y=-1450, z=1050)
    leaf = s3d.group("front_entry_door", door, pull)
    s3d.joint("front_entry_door_hinge", leaf, on=s3d.bbox(jamb, "+X-Z"), axis="Z", range=(0, 100))
    parts.append(leaf)
    return s3d.assembly("c12_rambler_split_vestibule_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_rambler_split_vestibule_3x3.glb")
