"""wall_shinobi_balcony — dark concrete wall with cut window and cantilevered cyan balcony.

Envelope: 3000 x 700 x 3000 mm (X in [-1500, +1500], Y in [-600, +100], Z in [0, 3000]).
Real s3d.cut window opening holds recessed window frame + translucent sky glass; 500 mm
cantilevered steel balcony carries stanchions, glowing cyan parapet glass, and handrail.
"""
import sand3d as s3d

CONCRETE = ("concrete", "#2b313a")
FRAME_STEEL = ("steel", "#1b2028")
DECK_STEEL = ("steel", "#252c36")
RAIL_STEEL = ("brushed_steel", "#b4b7bb")
SKY_GLASS = ("glass", "#66b8e8")
CYBER_GLASS = ("glass", "#38d9f5")

PIECE_META = {"no_collider": ["handrail"]}


def build():
    core_wall = s3d.material(
        s3d.box("core_wall", 3000, 200, 3000), *CONCRETE
    )
    core_wall = s3d.cut(
        core_wall,
        s3d.at(s3d.box("win_cut", 1800, 220, 1400), y=0, z=900),
    )

    win_frame = s3d.material(
        s3d.at(s3d.box("win_frame", 1800, 80, 1400), y=20, z=900), *FRAME_STEEL
    )
    win_frame = s3d.cut(
        win_frame,
        s3d.at(s3d.box("win_frame_cut", 1740, 100, 1340), y=20, z=930),
    )
    window_glass = s3d.material(
        s3d.at(s3d.box("window_glass", 1780, 16, 1380), y=20, z=910),
        *SKY_GLASS,
        opacity=0.45,
    )

    balcony_deck = s3d.material(
        s3d.at(s3d.box("balcony_deck", 3000, 500, 160), y=-350, z=0), *DECK_STEEL
    )
    bracket_l = s3d.material(
        s3d.at(s3d.box("bracket_l", 80, 420, 140), x=-1460, y=-310, z=160), *FRAME_STEEL
    )
    bracket_r = s3d.material(
        s3d.at(s3d.box("bracket_r", 80, 420, 140), x=+1460, y=-310, z=160), *FRAME_STEEL
    )
    post_l = s3d.material(
        s3d.at(s3d.box("post_l", 80, 80, 1000), x=-1460, y=-560, z=160), *DECK_STEEL
    )
    post_r = s3d.material(
        s3d.at(s3d.box("post_r", 80, 80, 1000), x=+1460, y=-560, z=160), *DECK_STEEL
    )

    glass_rails = s3d.material(
        s3d.at(s3d.box("glass_rails", 2840, 30, 32), y=-560, z=228), *RAIL_STEEL
    )
    glass_rails = s3d.join(
        glass_rails,
        s3d.material(
            s3d.at(s3d.box("glass_rail_hi", 2840, 30, 32), y=-560, z=980), *RAIL_STEEL
        ),
    )
    parapet_glass = s3d.material(
        s3d.at(s3d.box("parapet_glass", 2840, 16, 720), y=-560, z=260),
        *CYBER_GLASS,
        opacity=0.45,
    )
    handrail = s3d.material(
        s3d.at(s3d.box("handrail", 3000, 60, 50), y=-570, z=1160), *RAIL_STEEL
    )

    return s3d.assembly(
        "wall_shinobi_balcony",
        core_wall,
        win_frame,
        window_glass,
        balcony_deck,
        bracket_l,
        bracket_r,
        post_l,
        post_r,
        glass_rails,
        parapet_glass,
        handrail,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_shinobi_balcony_3x3.glb")
