"""Bride-and-groom velvet sweetheart loveseat with scalloped shell backrest."""
import sand3d as s3d

BRASS = ("brass", "#D4A23E")
VELVET = ("velvet", "#E89EB4")
FABRIC = ("fabric", "#F8F4EE")

WIDTH = 1320
DEPTH = 680
HEIGHT = 880


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            for sy in (-1, 1):
                leg = s3d.at(
                    s3d.material(s3d.cone(f"brass_tapered_leg_{sx}_{sy}", 44, 220, d2=28), *BRASS),
                    x=sx * (WIDTH // 2 - 80),
                    y=sy * (DEPTH // 2 - 80),
                    z=0,
                )
                parts.append(leg)

    seat_frame = s3d.at(
        s3d.material(s3d.box("velvet_seat_frame", WIDTH - 40, DEPTH - 40, 140), *VELVET),
        z=220,
    )
    seat_cushion = s3d.at(
        s3d.material(s3d.box("velvet_seat_cushion", WIDTH - 120, DEPTH - 100, 110), *VELVET),
        z=360,
    )
    backrest = s3d.at(
        s3d.material(s3d.box("velvet_backrest", WIDTH - 40, 140, 420), *VELVET),
        y=DEPTH // 2 - 90,
        z=460,
    )
    parts.extend([seat_frame, seat_cushion, backrest])

    with s3d.facets(10):
        for sx in (-1, 1):
            scallop = s3d.at(
                s3d.material(s3d.cylinder(f"velvet_scallop_{sx}", 220, 120), *VELVET),
                x=sx * 260,
                y=DEPTH // 2 - 90,
                z=HEIGHT - 220,
                rx=90,
            )
            parts.append(scallop)

    with s3d.facets(8):
        for sx in (-1, 1):
            bolster = s3d.at(
                s3d.material(s3d.cylinder(f"fabric_bolster_pillow_{sx}", 180, 240), *FABRIC),
                x=sx * (WIDTH // 2 - 160),
                y=-40,
                z=470,
                rx=90,
            )
            parts.append(bolster)

    return s3d.assembly("sd_sweetheart_chair_love_seat_velvet_settee", *parts)
