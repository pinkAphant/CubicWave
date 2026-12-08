"""Stylized low-poly leaping Bengal tiger carousel mount on brass pole."""
import sand3d as s3d

ORANGE = ("painted_metal", "#E06820")
STRIPE = ("painted_metal", "#1E2024")
BRASS = ("brass", "#D8AE42")
WHITE = ("painted_metal", "#F4F0E6")


def build():
    parts = []
    with s3d.facets(12):
        # Brass pole seated at z=0
        pole = s3d.at(s3d.cylinder("brass_pole", 48, 1720), x=0, y=0, z=0)
        base = s3d.at(s3d.cylinder("pole_base", 140, 36), x=0, y=0, z=0)
        parts.extend([s3d.material(pole, *BRASS), s3d.material(base, *BRASS)])

        # Leaping tiger body (z=620..920)
        body = s3d.at(s3d.chamfer(s3d.box("tiger_body", 240, 680, 300), 40), x=0, y=0, z=620)
        head = s3d.at(s3d.chamfer(s3d.box("tiger_head", 220, 240, 220), 30), x=0, y=-420, z=780)
        snout = s3d.at(s3d.box("tiger_snout", 120, 100, 90), x=0, y=-560, z=820)
        ear_l = s3d.at(s3d.box("tiger_ear_l", 56, 56, 70), x=-70, y=-380, z=980)
        ear_r = s3d.at(s3d.box("tiger_ear_r", 56, 56, 70), x=70, y=-380, z=980)

        # Stretched front & rear legs
        leg_fl = s3d.at(s3d.box("leg_fl", 56, 56, 260), x=-80, y=-240, z=680, rx=25)
        leg_fr = s3d.at(s3d.box("leg_fr", 56, 56, 260), x=80, y=-240, z=680, rx=25)
        leg_rl = s3d.at(s3d.box("leg_rl", 64, 64, 280), x=-85, y=240, z=640, rx=-30)
        leg_rr = s3d.at(s3d.box("leg_rr", 64, 64, 280), x=85, y=240, z=640, rx=-30)

        # Curved tail
        tail = s3d.at(s3d.box("tiger_tail", 48, 280, 48), x=0, y=420, z=820, rx=-25)

        # Dark stripe plates on flanks
        stripe_l = s3d.at(s3d.box("stripe_l", 20, 40, 180), x=-124, y=-40, z=680)
        stripe_r = s3d.at(s3d.box("stripe_r", 20, 40, 180), x=124, y=-40, z=680)
        stripe_l2 = s3d.at(s3d.box("stripe_l2", 20, 40, 180), x=-124, y=100, z=680)
        stripe_r2 = s3d.at(s3d.box("stripe_r2", 20, 40, 180), x=124, y=100, z=680)

    parts.extend([
        s3d.material(body, *ORANGE),
        s3d.material(head, *ORANGE),
        s3d.material(snout, *WHITE),
        s3d.material(ear_l, *ORANGE),
        s3d.material(ear_r, *ORANGE),
        s3d.material(leg_fl, *ORANGE),
        s3d.material(leg_fr, *ORANGE),
        s3d.material(leg_rl, *ORANGE),
        s3d.material(leg_rr, *ORANGE),
        s3d.material(tail, *ORANGE),
        s3d.material(stripe_l, *STRIPE),
        s3d.material(stripe_r, *STRIPE),
        s3d.material(stripe_l2, *STRIPE),
        s3d.material(stripe_r2, *STRIPE),
    ])
    return s3d.assembly("ev_carousel_ride_carousel_tiger", *parts)
