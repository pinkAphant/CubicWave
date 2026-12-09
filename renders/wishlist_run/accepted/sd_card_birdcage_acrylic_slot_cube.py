"""Clear acrylic wedding card box with brass corner brackets and hinged lid."""
import sand3d as s3d

GLASS = ("glass", "#E2F2F8")
BRASS = ("brass", "#D6A83A")

W, D, H = 280, 280, 300


def build():
    parts = []
    # Hollowed acrylic cube (260x260x280) with top card slot
    cube_outer = s3d.at(s3d.material(s3d.box("acrylic_cube_outer", 260, 260, 280), *GLASS), z=0)
    cube_cav = s3d.at(s3d.box("cube_cavity", 236, 236, 256), z=12)
    slot_cut = s3d.at(s3d.box("card_slot_cut", 140, 24, 20), z=264)
    cube = s3d.cut(cube_outer, cube_cav, slot_cut)
    parts.append(cube)

    # Brass corner brackets at 4 vertical corners
    for i, (cx, cy) in enumerate([(-126, -126), (126, -126), (-126, 126), (126, 126)]):
        bracket = s3d.at(s3d.material(s3d.box(f"brass_bracket_{i}", 28, 28, 280), *BRASS), x=cx, y=cy, z=0)
        parts.append(bracket)

    # Hinged top lid with lock plate
    lid_plate = s3d.at(s3d.material(s3d.box("lid_plate", 260, 260, 20), *GLASS), z=280)
    lock_plate = s3d.at(s3d.material(s3d.box("brass_lock_plate", 48, 16, 24), *BRASS), y=-132, z=268)
    lid_grp = s3d.group("lid_hinge_group", lid_plate, lock_plate)
    parts.append(s3d.joint("lid_hinge", lid_grp, on=s3d.bbox(cube, "+Y+Z"), kind="revolute", axis="X", range=(0, 95)))

    return s3d.assembly("sd_card_birdcage_acrylic_slot_cube", *parts)
