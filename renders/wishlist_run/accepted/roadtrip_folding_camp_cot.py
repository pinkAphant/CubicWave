"""Folding aluminum-leg army camp cot with taut canvas sleeping deck."""
import sand3d as s3d

ALU = ("aluminium", "#C4CCD2")
CANVAS = ("fabric", "#5D6648")
RUBBER = ("rubber", "#22252A")


def build():
    parts = []
    # 4 rubber foot pads at z=0..24
    for i, (fx, fy) in enumerate(((-320, -880), (320, -880), (-320, 880), (320, 880))):
        parts.append(s3d.at(s3d.material(s3d.box(f"foot_pad_{i}", 44, 44, 24), *RUBBER), x=fx, y=fy, z=0))

    # X-leg folding aluminum frame (left & right)
    for side, sx in (("left", -320), ("right", 320)):
        parts.append(s3d.at(s3d.material(s3d.box(f"x_leg_a_{side}", 28, 28, 360), *ALU), x=sx, y=-880, z=24, rx=22))
        parts.append(s3d.at(s3d.material(s3d.box(f"x_leg_b_{side}", 28, 28, 360), *ALU), x=sx, y=880, z=24, rx=-22))
        parts.append(s3d.at(s3d.material(s3d.box(f"side_rail_{side}", 32, 1940, 32), *ALU), x=sx, y=0, z=340))

    # Cross end rails
    parts.append(s3d.at(s3d.material(s3d.box("head_rail", 672, 32, 32), *ALU), y=-954, z=340))
    parts.append(s3d.at(s3d.material(s3d.box("foot_rail", 672, 32, 32), *ALU), y=954, z=340))

    # Taut canvas sleeping deck (740 x 1940 x 68 at z=372..440)
    deck = s3d.at(s3d.material(s3d.box("canvas_deck", 740, 1940, 68), *CANVAS), z=372)
    parts.append(deck)

    return s3d.assembly("roadtrip_folding_camp_cot", *parts)
