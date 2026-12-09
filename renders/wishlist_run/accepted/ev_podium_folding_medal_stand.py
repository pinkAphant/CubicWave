"""Modular aluminium nesting 3-box podium with rubber treads and handles."""
import sand3d as s3d

ALU = ("aluminium", "#C4CCD4")
RUBBER = ("rubber", "#202428")

WIDTH = 1950
DEPTH = 780


def build():
    parts = []
    # 1st place (center, 680 mm tall), 2nd (left, 480 mm), 3rd (right, 320 mm)
    blocks = [
        ("first", 0, 680, 650, 650),
        ("second", -650, 480, 650, 650),
        ("third", 650, 320, 650, 650),
    ]
    for name, cx, h, w, d in blocks:
        block = s3d.at(s3d.material(s3d.box(f"podium_{name}_block", w, d, h), *ALU), x=cx, z=0)
        tread = s3d.at(s3d.material(s3d.box(f"podium_{name}_tread", w - 20, d - 20, 16), *RUBBER), x=cx, z=h)
        parts.extend([block, tread])

    # Carry handles on outer sides of 2nd and 3rd place blocks
    for side, cx in [("left", -650 - 325 - 12), ("right", 650 + 325 + 12)]:
        handle = s3d.at(s3d.material(s3d.box(f"podium_{side}_handle", 24, 180, 40), *RUBBER), x=cx, z=220)
        parts.append(handle)

    return s3d.assembly("ev_podium_folding_medal_stand", *parts)
