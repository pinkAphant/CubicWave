"""Brass concert tuba resting upright on a heavy-duty floor stand."""
import sand3d as s3d

BRASS = ("brass", "#DFB03C")
CHROME = ("chrome", "#D8DEE6")
STEEL = ("steel", "#23262C")

WIDTH = 520
DEPTH = 440
HEIGHT = 1020


def build():
    parts = []
    with s3d.facets(8):
        # Heavy-duty floor stand seated at z=0
        base_plate = s3d.at(
            s3d.material(s3d.box("stand_base_plate", 340, 340, 24), *STEEL),
            z=0,
        )
        parts.append(base_plate)

        for i, (sx, sy) in enumerate([(-1, -1), (1, -1), (-1, 1), (1, 1)]):
            foot = s3d.at(
                s3d.material(s3d.box(f"stand_foot_{i}", 44, 44, 16), *STEEL),
                x=sx * 140,
                y=sy * 140,
                z=0,
            )
            parts.append(foot)

        # Central upright cradle post + U-yoke arms
        post = s3d.at(
            s3d.material(s3d.box("stand_cradle_post", 48, 48, 420), *STEEL),
            y=120,
            z=24,
        )
        yoke_bar = s3d.at(
            s3d.material(s3d.box("stand_yoke_bar", 260, 36, 36), *STEEL),
            y=120,
            z=420,
        )
        arm_l = s3d.at(
            s3d.material(s3d.box("stand_yoke_arm_l", 32, 140, 32), *STEEL),
            x=-114,
            y=60,
            z=420,
        )
        arm_r = s3d.at(
            s3d.material(s3d.box("stand_yoke_arm_r", 32, 140, 32), *STEEL),
            x=114,
            y=60,
            z=420,
        )
        parts.extend([post, yoke_bar, arm_l, arm_r])

        # Massive flared brass bell (z=440..1020)
        bell = s3d.at(
            s3d.material(
                s3d.cone("tuba_bell", 110, 580, d2=340),
                *BRASS,
            ),
            x=-110,
            y=-40,
            z=440,
        )
        parts.append(bell)

        # Coiled bows & main tubing
        bow_bot = s3d.at(
            s3d.material(s3d.cylinder("tuba_bow_bottom", 110, 220), *BRASS),
            x=-110,
            y=-40,
            z=380,
            ry=90,
        )
        bow_side = s3d.at(
            s3d.material(s3d.cylinder("tuba_bow_side", 96, 320), *BRASS),
            x=100,
            y=-40,
            z=420,
        )
        leadpipe = s3d.at(
            s3d.material(s3d.cylinder("tuba_leadpipe", 36, 420), *BRASS),
            x=140,
            y=-40,
            z=420,
        )
        parts.extend([bow_bot, bow_side, leadpipe])

        # 4 chrome piston valves
        for i in range(4):
            valve = s3d.at(
                s3d.material(s3d.cylinder(f"tuba_valve_{i}", 34, 140), *CHROME),
                x=-20 + i * 44,
                y=-110,
                z=560,
            )
            parts.append(valve)

    return s3d.assembly("hobby_tuba_upright_stand", *parts)
