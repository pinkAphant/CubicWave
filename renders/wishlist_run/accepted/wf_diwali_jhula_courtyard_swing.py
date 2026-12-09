"""Carved teakwood courtyard jhula swing with brass chains and marigold drapes."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3620")
BRASS = ("brass", "#D8A84E")
MARIGOLD = ("light", "#F5A623")
LEAF = ("leaf", "#2E7D32")

WIDTH = 1850
DEPTH = 950
HEIGHT = 2150


def build():
    parts = []
    # Four turned walnut A-frame pillars seated at z=0
    for sx in (-1, 1):
        for sy in (-1, 1):
            foot = s3d.at(
                s3d.material(s3d.box(f"pillar_foot_{sx}_{sy}", 140, 140, 60), *WALNUT),
                x=sx * (WIDTH // 2 - 70),
                y=sy * (DEPTH // 2 - 70),
                z=0,
            )
            pillar = s3d.at(
                s3d.material(s3d.box(f"pillar_{sx}_{sy}", 90, 90, HEIGHT - 60), *WALNUT),
                x=sx * (WIDTH // 2 - 70),
                y=sy * (DEPTH // 2 - 70),
                z=60,
            )
            parts.extend([foot, pillar])

    # Top crossbeams
    top_beam_f = s3d.at(
        s3d.material(s3d.box("top_beam_front", WIDTH, 90, 90), *WALNUT),
        x=0,
        y=-(DEPTH // 2 - 70),
        z=HEIGHT - 90,
    )
    top_beam_b = s3d.at(
        s3d.material(s3d.box("top_beam_back", WIDTH, 90, 90), *WALNUT),
        x=0,
        y=DEPTH // 2 - 70,
        z=HEIGHT - 90,
    )
    top_beam_l = s3d.at(
        s3d.material(s3d.box("top_beam_left", 90, DEPTH - 180, 90), *WALNUT),
        x=-(WIDTH // 2 - 70),
        y=0,
        z=HEIGHT - 90,
    )
    top_beam_r = s3d.at(
        s3d.material(s3d.box("top_beam_right", 90, DEPTH - 180, 90), *WALNUT),
        x=WIDTH // 2 - 70,
        y=0,
        z=HEIGHT - 90,
    )
    parts.extend([top_beam_f, top_beam_b, top_beam_l, top_beam_r])

    # Carved walnut bench seat on `swing_hinge`
    seat = s3d.at(
        s3d.material(s3d.box("jhula_seat", 1200, 420, 56), *WALNUT),
        x=0,
        y=0,
        z=420,
    )
    backrest = s3d.at(
        s3d.material(s3d.box("jhula_backrest", 1200, 48, 420), *WALNUT),
        x=0,
        y=186,
        z=476,
    )
    arm_l = s3d.at(
        s3d.material(s3d.box("jhula_arm_l", 48, 380, 180), *WALNUT),
        x=-576,
        y=0,
        z=476,
    )
    arm_r = s3d.at(
        s3d.material(s3d.box("jhula_arm_r", 48, 380, 180), *WALNUT),
        x=576,
        y=0,
        z=476,
    )

    # Brass chains connecting seat to top beams
    for sx in (-1, 1):
        chain = s3d.at(
            s3d.material(s3d.box(f"brass_chain_{sx}", 24, 24, HEIGHT - 90 - 476), *BRASS),
            x=sx * 520,
            y=0,
            z=476,
        )
        parts.append(chain)

    # Marigold garland draped across front of seat
    for i in range(5):
        mx = -400 + i * 200
        flower = s3d.at(
            s3d.material(s3d.box(f"marigold_{i}", 80, 80, 80), *MARIGOLD),
            x=mx,
            y=-220,
            z=420,
        )
        parts.append(flower)

    swing_group = s3d.group("jhula_swing_group", seat, backrest, arm_l, arm_r)
    s3d.joint(
        "swing_hinge",
        swing_group,
        on=s3d.bbox(top_beam_f, "-Z"),
        kind="revolute",
        axis="X",
        range=(-25, 25),
    )
    parts.append(swing_group)

    return s3d.assembly("wf_diwali_jhula_courtyard_swing", *parts)
