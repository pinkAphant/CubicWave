"""codelock_hatch_floor_cellar — 1100x1100x180 mm flush steel floor cellar hatch.

Bolted perimeter curb framing a diamond-plate lid with a recessed brass keypad
lock box, hinged via s3d.joint('cellar_hatch_hinge', ..., kind='revolute',
axis='Y', range=(0, 95)).
"""
import sand3d as s3d

STEEL = ("steel", "#45494E")
PLATE = ("brushed_steel", "#8C9298")
BRASS = ("brass", "#C49A42")

W, D, H = 1100, 1100, 180


def build():
    curb = s3d.material(s3d.at(s3d.box("curb_frame", 1100, 1100, 120), z=0), *STEEL)
    curb = s3d.cut(curb, s3d.at(s3d.box("curb_void", 900, 900, 120), z=0))
    curb = s3d.chamfer(curb, 12)

    lid = s3d.material(s3d.at(s3d.box("diamond_plate_lid", 940, 940, 40), z=120), *PLATE)
    lid = s3d.chamfer(lid, 8)
    treads = []
    for i in range(4):
        treads.append(s3d.material(
            s3d.at(s3d.box(f"tread_a_{i}", 820, 26, 12), x=0, y=-330 + i * 220, z=156), *PLATE))
        treads.append(s3d.material(
            s3d.at(s3d.box(f"tread_b_{i}", 26, 820, 12), x=-330 + i * 220, y=0, z=156), *PLATE))
    lid = s3d.join(lid, *treads)

    keypad = s3d.material(s3d.at(s3d.box("keypad_lock_box", 150, 150, 30), x=340, y=-340, z=146), *BRASS)
    keypad = s3d.chamfer(keypad, 6)

    leaf = s3d.group("hatch_leaf", lid, keypad)
    s3d.joint("cellar_hatch_hinge", leaf, on=s3d.bbox(curb, "-X+Z"),
              kind="revolute", axis="Y", range=(0, 95))

    return s3d.assembly("codelock_hatch_floor_cellar", curb, leaf)
