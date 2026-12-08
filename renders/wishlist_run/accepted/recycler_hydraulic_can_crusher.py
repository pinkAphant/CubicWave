"""Vertical hydraulic scrap-can crusher stand with C-frame chamber and catch chute."""
import sand3d as s3d

STEEL = ("steel", "#4A4E52")
RAM_STEEL = ("steel", "#787E84")
CRUSHER_RED = ("painted_metal", "#A83226")
MOTOR_BLUE = ("painted_metal", "#385A78")


def build():
    parts = []
    # Four angle-iron legs (680 x 560 footprint)
    for lx in (-320, 320):
        for ly in (-260, 260):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{lx}_{ly}", 40, 40, 420), *STEEL), x=lx, y=ly, z=0))

    # Bottom catch chute tray (z=420..440)
    chute = s3d.at(s3d.material(s3d.box("catch_chute", 680, 560, 20), *STEEL), x=0, y=0, z=420)
    parts.append(chute)

    # Open C-frame crushing chamber (z=440..1140)
    back_wall = s3d.at(s3d.material(s3d.box("crusher_back", 680, 40, 700), *CRUSHER_RED), x=0, y=260, z=440)
    side_l = s3d.at(s3d.material(s3d.box("crusher_side_l", 40, 560, 700), *CRUSHER_RED), x=-320, y=0, z=440)
    side_r = s3d.at(s3d.material(s3d.box("crusher_side_r", 40, 560, 700), *CRUSHER_RED), x=320, y=0, z=440)
    top_beam = s3d.at(s3d.material(s3d.box("crusher_top_beam", 680, 560, 40), *CRUSHER_RED), x=0, y=0, z=1100)
    parts.extend([back_wall, side_l, side_r, top_beam])

    # Top hydraulic ram cylinder (z=1140..1320)
    with s3d.facets(14):
        ram_cyl = s3d.at(s3d.material(s3d.cylinder("hydraulic_ram", 140, 180), *RAM_STEEL), x=0, y=0, z=1140)
        parts.append(ram_cyl)

    # Side motor tank on -X
    motor = s3d.at(s3d.material(s3d.box("motor_tank", 120, 240, 280), *MOTOR_BLUE), x=-280, y=0, z=520)
    parts.append(motor)

    return s3d.assembly("recycler_hydraulic_can_crusher", *parts)
