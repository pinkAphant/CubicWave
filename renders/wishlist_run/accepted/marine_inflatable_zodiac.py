"""Rigid-hull inflatable rescue dinghy with outboard motor."""
import sand3d as s3d

RUBBER = ("rubber", "#D85824")
ALU = ("aluminium", "#C4CC2D")
STEEL = ("steel", "#2C3034")
ROPE = ("fabric", "#E8E2D0")


def build():
    parts = []
    # Rigid aluminium deck floor seated at z=0
    deck = s3d.at(s3d.material(s3d.box("rigid_deck_floor", 1280, 2800, 40), *ALU), z=0)
    parts.append(deck)

    # U-shaped perimeter pontoon tubes (outer width 1680 mm, length 3820 mm)
    with s3d.facets(8):
        tube_l = s3d.at(s3d.material(s3d.cylinder("pontoon_tube_left", 400, 3420), *RUBBER), x=-640, y=-200, z=200, rx=90)
        tube_r = s3d.at(s3d.material(s3d.cylinder("pontoon_tube_right", 400, 3420), *RUBBER), x=640, y=-200, z=200, rx=90)
        tube_bow = s3d.at(s3d.material(s3d.cylinder("pontoon_tube_bow", 400, 1280), *RUBBER), x=-640, y=1710, z=200, ry=90)
        parts.extend([tube_l, tube_r, tube_bow])

    # Grab ropes along outer gunwales
    for side, sx in [("left", -820), ("right", 820)]:
        for idx, ry_pos in enumerate([-1200, -400, 400, 1200]):
            rope = s3d.at(s3d.material(s3d.box(f"grab_rope_{side}_{idx}", 40, 120, 40), *ROPE), x=sx, y=ry_pos, z=380)
            parts.append(rope)

    # Rear outboard motor (max Y = 1910)
    motor_cowl = s3d.at(s3d.material(s3d.box("outboard_motor_cowl", 320, 360, 420), *STEEL), x=0, y=1560, z=280)
    motor_leg = s3d.at(s3d.material(s3d.box("outboard_motor_leg", 120, 140, 480), *STEEL), x=0, y=1560, z=0)
    parts.extend([motor_cowl, motor_leg])

    return s3d.assembly("marine_inflatable_zodiac", *parts)
