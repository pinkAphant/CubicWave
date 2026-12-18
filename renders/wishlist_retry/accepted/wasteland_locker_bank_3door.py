"""Weathered 3-column steel personnel locker bank with three hinged doors."""
import sand3d as s3d

SAGE = ("painted_metal", "#5C685E")
DARK = ("painted_metal", "#383E3A")
STEEL = ("steel", "#42484E")
BRASS = ("brass", "#B8903C")

W, D, H = 1140, 480, 1850


def build():
    parts = []
    # 100 mm legs seated at z=0
    with s3d.facets(8):
        for lx in (-520, 520):
            for ly in (-190, 190):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"leg_{lx}_{ly}", 44, 100), *STEEL), x=lx, y=ly, z=0))

    # Hollowed sage-green steel carcass (1140 x 460 x 1750 at z=100)
    carcass = s3d.at(s3d.box("locker_carcass", 1140, 460, 1750), z=100)
    for cx in (-360, 0, 360):
        cavity = s3d.at(s3d.box(f"cavity_{cx}", 320, 420, 1620), x=cx, y=-20, z=160)
        carcass = s3d.cut(carcass, cavity)
    parts.append(s3d.material(carcass, *SAGE))

    # Three hinged louvered doors with card-slot frames and padlock hasps
    for idx, cx in enumerate((-360, 0, 360), start=1):
        door_panel = s3d.at(s3d.box(f"locker_door_{idx}", 340, 20, 1640), x=cx, y=-230, z=150)
        # Carve 3 louver slots
        for lz in (320, 1420, 1520):
            slot = s3d.at(s3d.box(f"louver_{idx}_{lz}", 240, 30, 24), x=cx, y=-230, z=lz)
            door_panel = s3d.cut(door_panel, slot)
        door_panel = s3d.material(door_panel, *SAGE)

        card_frame = s3d.at(s3d.material(s3d.box(f"card_slot_{idx}", 110, 14, 140), *DARK), x=cx, y=-242, z=1180)
        hasp = s3d.at(s3d.material(s3d.box(f"padlock_hasp_{idx}", 44, 16, 64), *BRASS), x=cx + 120, y=-242, z=960)
        door_grp = s3d.group(f"locker_door_group_{idx}", door_panel, card_frame, hasp)
        s3d.joint(f"locker_{idx}", door_grp, on=s3d.bbox(parts[0], "-X-Y"), kind="revolute", axis="Z", range=(0, 100))
        parts.append(door_grp)

    return s3d.assembly("wasteland_locker_bank_3door", *parts)
