"""Carved oak Bavarian brewer-guild wall crest with mash paddles, barley, and brass crown."""
import sand3d as s3d

OAK = ("oak", "#6B4226")
BRASS = ("brass", "#D8A84E")
CREAM = ("birch", "#E8D8B8")


def build():
    parts = []
    # Shield body seated at z=0 (y in [-24, +24])
    shield_pts = [
        (-240, 580),
        (240, 580),
        (220, 260),
        (120, 60),
        (0, 0),
        (-120, 60),
        (-220, 260),
    ]
    shield = s3d.at(
        s3d.material(s3d.extrude("oak_shield", s3d.poly(shield_pts), 48), *OAK),
        y=24,
        z=0,
        rx=90,
    )
    parts.append(shield)

    # Crossed mash paddles (y in [-48, -24])
    for side, rz in ((-1, 32), (1, -32)):
        paddle_shaft = s3d.at(
            s3d.material(s3d.box(f"paddle_shaft_{side}", 24, 16, 320), *OAK),
            x=side * 40,
            y=-32,
            z=140,
            ry=rz,
        )
        paddle_blade = s3d.at(
            s3d.material(s3d.box(f"paddle_blade_{side}", 64, 16, 96), *CREAM),
            x=side * 110,
            y=-32,
            z=360,
            ry=rz,
        )
        parts.extend([paddle_shaft, paddle_blade])

    # Barley sheaves flanking sides
    for side in (-1, 1):
        sheaf = s3d.at(
            s3d.material(s3d.box(f"barley_sheaf_{side}", 48, 20, 180), *BRASS),
            x=side * 170,
            y=-30,
            z=220,
        )
        parts.append(sheaf)

    # Brass crown at top center
    crown_base = s3d.at(
        s3d.material(s3d.box("crown_base", 140, 20, 36), *BRASS),
        x=0,
        y=-30,
        z=490,
    )
    crown_peak = s3d.at(
        s3d.material(s3d.wedge("crown_peak", 140, 20, 54, top=20), *BRASS),
        x=0,
        y=-30,
        z=526,
    )
    parts.extend([crown_base, crown_peak])

    return s3d.assembly("wf_euro_guild_crest_shield", *parts)
