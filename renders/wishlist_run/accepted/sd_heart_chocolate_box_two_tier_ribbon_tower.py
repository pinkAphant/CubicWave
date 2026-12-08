"""Two-tier stacked heart gift boxes crowned with a brass satin bow."""
import sand3d as s3d

HEART_PTS = [
    (0, -100), (-70, -30), (-100, 20), (-95, 65), (-65, 95),
    (-30, 95), (0, 65), (30, 95), (65, 95), (95, 65),
    (100, 20), (70, -30),
]

FABRIC_RED = ("fabric", "#C41E3A")
FABRIC_PINK = ("fabric", "#F4D0DC")
BRASS = ("brass", "#D6A83A")


def build():
    parts = []
    with s3d.facets(12):
        lower = s3d.at(s3d.material(s3d.extrude("lower_heart_box", s3d.poly(HEART_PTS), 60), *FABRIC_RED), z=0)
        upper = s3d.at(s3d.material(s3d.extrude("upper_heart_box", s3d.poly(HEART_PTS), 50), *FABRIC_PINK), z=60)
        parts.extend([lower, upper])

    # Sculptural brass satin bow at z=110..220
    bow_knot = s3d.at(s3d.material(s3d.box("bow_knot", 36, 36, 36), *BRASS), z=110)
    loop_l = s3d.at(s3d.material(s3d.box("bow_loop_l", 72, 28, 48), *BRASS), x=-54, z=118)
    loop_r = s3d.at(s3d.material(s3d.box("bow_loop_r", 72, 28, 48), *BRASS), x=54, z=118)
    tail_l = s3d.at(s3d.material(s3d.box("bow_tail_l", 28, 20, 60), *BRASS), x=-24, y=-24, z=110)
    tail_r = s3d.at(s3d.material(s3d.box("bow_tail_r", 28, 20, 60), *BRASS), x=24, y=-24, z=110)
    parts.extend([bow_knot, loop_l, loop_r, tail_l, tail_r])

    return s3d.assembly("sd_heart_chocolate_box_two_tier_ribbon_tower", *parts)
