"""Pair of retro pink plastic lawn flamingos on chrome wire legs in turf base."""
import sand3d as s3d

PINK = ("glossy_plastic", "#ff6ea0")
CHROME = ("chrome", "#d0d6dc")
TURF = ("grass", "#3a7a38")

WIDTH = 480
DEPTH = 320
HEIGHT = 760


def build():
    parts = []
    # Turf base seated at z=0
    turf_base = s3d.at(s3d.material(s3d.box("turf_base", WIDTH, DEPTH, 24), *TURF), z=0)
    parts.append(turf_base)

    with s3d.facets(8):
        # Flamingo 1 (left, upright, x=-120)
        parts.append(s3d.at(s3d.material(s3d.cylinder("flamingo_1_leg_l", 14, 260), *CHROME), x=-145, y=0, z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flamingo_1_leg_r", 14, 260), *CHROME), x=-95, y=0, z=24))
        parts.append(s3d.at(s3d.material(s3d.sphere("flamingo_1_body", 150), *PINK), x=-120, y=0, z=260))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flamingo_1_neck", 36, 280), *PINK), x=-120, y=0, z=380))
        parts.append(s3d.at(s3d.material(s3d.sphere("flamingo_1_head", 64), *PINK), x=-120, y=0, z=650))
        parts.append(s3d.at(s3d.material(s3d.cone("flamingo_1_beak", 36, 56, d2=10), *CHROME), x=-120, y=-28, z=660, rx=180))

        # Flamingo 2 (right, pecking, x=+120)
        parts.append(s3d.at(s3d.material(s3d.cylinder("flamingo_2_leg_l", 14, 240), *CHROME), x=95, y=0, z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flamingo_2_leg_r", 14, 240), *CHROME), x=145, y=0, z=24))
        parts.append(s3d.at(s3d.material(s3d.sphere("flamingo_2_body", 150), *PINK), x=120, y=0, z=240))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flamingo_2_neck", 36, 220), *PINK), x=120, y=0, z=360, rx=45))
        parts.append(s3d.at(s3d.material(s3d.sphere("flamingo_2_head", 64), *PINK), x=120, y=-150, z=480))
        parts.append(s3d.at(s3d.material(s3d.cone("flamingo_2_beak", 36, 56, d2=10), *CHROME), x=120, y=-170, z=460, rx=180))

    return s3d.assembly("cozy_lawn_flamingo_pair_metal", *parts)
