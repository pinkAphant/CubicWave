"""Retro desktop rotary Rolodex card file with twin-arm cradle, steel axle drum, fanned index cards, and fluted knobs."""
import sand3d as s3d

PLASTIC = ("plastic", "#24262A")
STEEL = ("brushed_steel", "#969CA2")
CARD = ("plastic", "#E4E0D6")

WIDTH = 185
DEPTH = 210
HEIGHT = 165


def build():
    parts = []
    # Twin-arm plastic cradle base seated at z=0
    for side, sx in [("left", -1), ("right", 1)]:
        foot = s3d.at(
            s3d.material(s3d.box(f"cradle_foot_{side}", 22, DEPTH, 16), *PLASTIC),
            x=sx * 72,
            z=0,
        )
        arm = s3d.at(
            s3d.material(s3d.box(f"cradle_arm_{side}", 18, 120, 110), *PLASTIC),
            x=sx * 72,
            z=16,
        )
        parts.extend([foot, arm])

    # Brushed steel axle drum
    with s3d.facets(14):
        axle = s3d.at(
            s3d.material(s3d.cylinder("steel_axle_drum", 118, 126), *STEEL),
            x=-63,
            z=92,
            ry=90,
        )
        parts.append(axle)

    # Fanned index cards around drum
    for i in range(8):
        ang = i * 45
        card = s3d.at(
            s3d.material(s3d.box(f"index_card_{i}", 10, 104, 48), *CARD),
            x=-48 + i * 14,
            y=0,
            z=112,
            rx=ang,
        )
        parts.append(card)

    # Twin fluted turning knobs on outer arms
    with s3d.facets(8):
        for side, sx in [("left", -1), ("right", 1)]:
            knob = s3d.at(
                s3d.material(s3d.cylinder(f"turning_knob_{side}", 34, 22), *PLASTIC),
                x=sx * 82 if sx > 0 else sx * 82 - 22,
                z=92,
                ry=90,
            )
            parts.append(knob)

    return s3d.assembly("retro_rolodex_desk_unit", *parts)
