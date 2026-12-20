"""Retro desktop rotary Rolodex card file with twin-arm cradle, axle drum, and fluted knobs."""
import sand3d as s3d

PLASTIC = ("plastic", "#24262A")
STEEL = ("brushed_steel", "#969CA2")
CARD = ("plastic", "#E4E0D6")


def build():
    parts = []
    # Twin-arm plastic cradle base seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("cradle_foot_l", 24, 185, 16), *PLASTIC), x=-78, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cradle_foot_r", 24, 185, 16), *PLASTIC), x=78, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cradle_arm_l", 20, 140, 100), *PLASTIC), x=-78, z=16))
    parts.append(s3d.at(s3d.material(s3d.box("cradle_arm_r", 20, 140, 100), *PLASTIC), x=78, z=16))

    with s3d.facets(14):
        # Brushed steel axle drum
        parts.append(s3d.at(s3d.material(s3d.cylinder("steel_axle_drum", 108, 136), *STEEL), x=-68, z=110, ry=90))
        # Twin fluted turning knobs on front (-Y)
        parts.append(s3d.at(s3d.material(s3d.cylinder("turning_knob_left", 28, 24), *PLASTIC), x=-78, y=-70, z=110, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("turning_knob_right", 28, 24), *PLASTIC), x=78, y=-70, z=110, rx=90))

    # Fanned index cards around the drum (stepped in Y to avoid coplanar Z-fighting)
    for i in range(4):
        cy = -36 + i * 24
        cz = 110 + (i % 2) * 2
        parts.append(s3d.at(s3d.material(s3d.box(f"index_card_{i}", 126, 12, 72), *CARD), y=cy, z=cz))

    return s3d.assembly("retro_rolodex_desk_unit", *parts)
