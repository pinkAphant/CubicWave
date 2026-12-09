"""Lunar New Year zodiac tiger statue on a dark granite plinth."""
import sand3d as s3d

GRANITE = ("rock", "#2B2E33")
ORANGE = ("painted_metal", "#D97A26")
BLACK = ("painted_metal", "#1E2024")
WHITE = ("ceramic", "#F2EFE8")


def build():
    parts = []
    # Dark granite plinth (340 x 440 x 200)
    plinth = s3d.at(s3d.material(s3d.box("granite_plinth", 340, 440, 200), *GRANITE), z=0)
    parts.append(plinth)

    with s3d.facets(8):
        # Crouching tiger body (z=200..480)
        haunches = s3d.at(s3d.material(s3d.sphere("tiger_haunches", 260), *ORANGE), y=90, z=200)
        chest = s3d.at(s3d.material(s3d.sphere("tiger_chest", 220), *ORANGE), y=-60, z=240)
        head = s3d.at(s3d.material(s3d.sphere("tiger_head", 180), *ORANGE), y=-140, z=420)
        muzzle = s3d.at(s3d.material(s3d.sphere("tiger_muzzle", 90), *WHITE), y=-210, z=450)
        ear_l = s3d.at(s3d.material(s3d.sphere("tiger_ear_l", 56), *BLACK), x=-56, y=-120, z=560)
        ear_r = s3d.at(s3d.material(s3d.sphere("tiger_ear_r", 56), *BLACK), x=56, y=-120, z=560)
        front_l = s3d.at(s3d.material(s3d.cylinder("front_leg_l", 64, 220), *ORANGE), x=-64, y=-140, z=200)
        front_r = s3d.at(s3d.material(s3d.cylinder("front_leg_r", 64, 220), *ORANGE), x=64, y=-140, z=200)
        tail = s3d.at(s3d.material(s3d.cylinder("raised_tail", 48, 280), *ORANGE), x=110, y=140, z=240, rx=-35)
        stripe_1 = s3d.at(s3d.material(s3d.box("tiger_stripe_1", 220, 24, 24), *BLACK), y=-10, z=420)
        stripe_2 = s3d.at(s3d.material(s3d.box("tiger_stripe_2", 200, 24, 24), *BLACK), y=60, z=400)
        parts.extend([haunches, chest, head, muzzle, ear_l, ear_r, front_l, front_r, tail, stripe_1, stripe_2])

    return s3d.assembly("wf_lny_zodiac_tiger_plinth", *parts)
