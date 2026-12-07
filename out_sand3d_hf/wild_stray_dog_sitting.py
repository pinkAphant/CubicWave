"""Loyal blunt-faceted stray dog sitting patiently on haunches at z=0."""
import sand3d as s3d

LEATHER = ("leather", "#5A3822")
CHEST = ("fabric", "#EDE8DC")
NOSE = ("rubber", "#1C1E22")
EYE = ("glossy_plastic", "#141618")


def build():
    parts = []
    # Folded dark-brown leather hind haunches & rear paws grounded at z=0 (stepped Z to avoid coplanar z=0)
    for sx in (-1, 1):
        haunch = s3d.at(s3d.material(s3d.box(f"hind_haunch_{sx}", 110, 210, 200), *LEATHER), x=sx * 95, y=135, z=20)
        rear_paw = s3d.at(s3d.material(s3d.box(f"rear_paw_{sx}", 76, 130, 56), *LEATHER), x=sx * 95, y=-20, z=0)
        front_leg = s3d.at(s3d.material(s3d.box(f"front_leg_{sx}", 66, 66, 300), *LEATHER), x=sx * 75, y=-150, z=20)
        front_paw = s3d.at(s3d.material(s3d.box(f"front_paw_{sx}", 74, 100, 48), *LEATHER), x=sx * 75, y=-190, z=0)
        parts.extend([haunch, rear_paw, front_leg, front_paw])

    # Angled barrel chest with white fabric chest patch
    chest = s3d.at(s3d.material(s3d.box("barrel_chest", 220, 220, 380), *LEATHER), y=60, z=100, rx=34)
    patch = s3d.at(s3d.material(s3d.box("white_chest_patch", 130, 36, 180), *CHEST), y=-45, z=210, rx=34)
    parts.extend([chest, patch])

    # Sweeping bushy tail resting along ground on right (reaches x=+170 -> 340 mm, y=+320 -> 640 mm)
    tail = s3d.at(s3d.material(s3d.box("bushy_tail", 60, 200, 56), *LEATHER), x=134, y=214, z=4, rz=-15)
    parts.append(tail)

    # Curious blocky head, big snout, dark nose wedge, eyes, and twin floppy ears (top at z=660)
    head = s3d.at(s3d.material(s3d.box("dog_head", 170, 180, 160), *LEATHER), y=-130, z=470)
    snout = s3d.at(s3d.material(s3d.box("dog_snout", 104, 110, 76), *LEATHER), y=-255, z=480)
    nose = s3d.at(s3d.material(s3d.box("nose_wedge", 42, 30, 30), *NOSE), y=-306, z=536)
    parts.extend([head, snout, nose])

    for sx in (-1, 1):
        eye = s3d.at(s3d.material(s3d.box(f"eye_{sx}", 20, 16, 20), *EYE), x=sx * 48, y=-220, z=570)
        ear = s3d.at(s3d.material(s3d.box(f"floppy_ear_{sx}", 28, 70, 110), *LEATHER), x=sx * 95, y=-110, z=550, ry=sx * 12)
        parts.extend([eye, ear])

    return s3d.assembly("wild_stray_dog_sitting", *parts)
