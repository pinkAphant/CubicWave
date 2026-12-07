"""High-back velvet wingback armchair 820x840x1060mm."""
import sand3d as s3d

WIDTH = 820
DEPTH = 840
HEIGHT = 1060
LEG_H = 200
SEAT_H = 140
CUSHION_H = 130

WALNUT = ("walnut", "#4A2F1C")
VELVET_BASE = ("velvet", "#264A5E")
VELVET_CUSHION = ("velvet", "#2E5970")


def build():
    # 4 tapered walnut legs (48x48x200mm)
    legs = []
    with s3d.facets(8):
        for name, lx, ly in [
            ("leg_fl", -310, -310),
            ("leg_fr", 310, -310),
            ("leg_rl", -310, 310),
            ("leg_rr", 310, 310),
        ]:
            leg = s3d.at(
                s3d.material(s3d.cone(name, 34, LEG_H, d2=56), *WALNUT),
                x=lx,
                y=ly,
                z=0,
            )
            legs.append(leg)

    # Seat frame box (760x780x140 at z=200)
    seat_frame = s3d.at(
        s3d.material(s3d.chamfer(s3d.box("seat_frame", 760, 780, SEAT_H), 8), *VELVET_BASE),
        x=0,
        y=0,
        z=LEG_H,
    )

    # Rolled-profile armrests (110x760x360 at z=280, y=-420..+340)
    arm_l = s3d.at(
        s3d.material(s3d.chamfer(s3d.box("armrest_left", 110, 760, 360), 22), *VELVET_BASE),
        x=-355,
        y=-40,
        z=280,
    )
    arm_r = s3d.at(
        s3d.material(s3d.chamfer(s3d.box("armrest_right", 110, 760, 360), 22), *VELVET_BASE),
        x=355,
        y=-40,
        z=280,
    )

    # Tall sloped backrest (z=340..1060, y=+220..+420)
    back_bot = s3d.at(s3d.rect(680, 150, r=12), x=0, y=0, z=0)
    back_top = s3d.at(s3d.rect(640, 140, r=12), x=0, y=50, z=720)
    with s3d.facets(8):
        backrest = s3d.at(
            s3d.material(s3d.loft("sloped_backrest", back_bot, back_top), *VELVET_BASE),
            x=0,
            y=300,
            z=340,
        )

    # Two faceted forward-angled cheek wings (80x260x480 at z=580..1060)
    wing_bot = s3d.at(s3d.rect(80, 260, r=8), x=0, y=0, z=0)
    wing_top = s3d.at(s3d.rect(76, 220, r=8), x=0, y=40, z=480)
    with s3d.facets(6):
        wing_l = s3d.at(
            s3d.material(s3d.loft("cheek_wing_left", wing_bot, wing_top), *VELVET_BASE),
            x=-330,
            y=185,
            z=580,
        )
        wing_r = s3d.at(
            s3d.material(s3d.loft("cheek_wing_right", wing_bot, wing_top), *VELVET_BASE),
            x=330,
            y=185,
            z=580,
        )

    # Plump chamfered velvet seat cushion (580x580x130 at z=340, top z=470)
    cushion = s3d.at(
        s3d.material(
            s3d.chamfer(s3d.box("seat_cushion", 580, 580, CUSHION_H), 18),
            *VELVET_CUSHION,
        ),
        x=0,
        y=-75,
        z=LEG_H + SEAT_H,
    )

    return s3d.assembly(
        "armchair_wingback_velvet",
        *legs,
        seat_frame,
        arm_l,
        arm_r,
        backrest,
        wing_l,
        wing_r,
        cushion,
    )
