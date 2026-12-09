"""Nagado-daiko festival barrel drum on X-stand with bachi sticks."""
import sand3d as s3d

OAK = ("oak", "#6B3A22")
HEAD = ("fabric", "#EDE5D5")
PINE = ("pine", "#B88F58")
STAND = ("walnut", "#4E301B")


def build():
    parts = []
    with s3d.facets(12):
        # Crossed X-stand seated at z=0
        for sx in (-1, 1):
            leg_a = s3d.at(
                s3d.material(s3d.box(f"stand_leg_a_{sx}", 44, 44, 760), *STAND),
                x=sx * 220,
                y=-180,
                z=0,
                rx=-22,
            )
            leg_b = s3d.at(
                s3d.material(s3d.box(f"stand_leg_b_{sx}", 44, 44, 760), *STAND),
                x=sx * 220,
                y=180,
                z=0,
                rx=22,
            )
            parts.extend([leg_a, leg_b])

        # Staved oak barrel drum body (d=680, h=420) centered at z=420..840
        barrel = s3d.at(
            s3d.material(s3d.cylinder("taiko_barrel", 680, 420), *OAK),
            z=420,
        )
        parts.append(barrel)

        # Tacked fabric drumheads on top and bottom
        head_top = s3d.at(
            s3d.material(s3d.cylinder("taiko_head_top", 696, 24), *HEAD),
            z=840,
        )
        head_bot = s3d.at(
            s3d.material(s3d.cylinder("taiko_head_bot", 696, 24), *HEAD),
            z=400,
        )
        parts.extend([head_top, head_bot])

        # Pair of bachi drumsticks resting across the top head
        for sy in (-1, 1):
            stick = s3d.at(
                s3d.material(s3d.cylinder(f"bachi_stick_{sy}", 22, 340), *PINE),
                x=-170,
                y=sy * 60,
                z=874,
                ry=90,
            )
            parts.append(stick)

    return s3d.assembly("wf_jp_taiko_barrel_drum", *parts)
