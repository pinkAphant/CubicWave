"""Art Deco scalloped-shell `velvet` (#d86a92) cocktail lounge chair seated at z=0 on four tapered `brass` (#c9a24b) legs."""
import sand3d as s3d

VELVET = ("velvet", "#D86A92")
BRASS = ("brass", "#C9A24B")

WIDTH = 780
DEPTH = 740
HEIGHT = 820


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            for sy in (-1, 1):
                leg = s3d.at(
                    s3d.material(s3d.cone(f"tapered_brass_leg_{sx}_{sy}", 48, 320, d2=28), *BRASS),
                    x=sx * 280,
                    y=sy * 260,
                    z=0,
                )
                parts.append(leg)

    seat = s3d.at(s3d.material(s3d.box("scalloped_velvet_seat", WIDTH, DEPTH, 140), *VELVET), z=320)
    parts.append(seat)

    back = s3d.at(s3d.material(s3d.box("scalloped_velvet_backrest", WIDTH, 120, 360), *VELVET), y=310, z=460)
    parts.append(back)

    for sx in (-1, 1):
        arm = s3d.at(s3d.material(s3d.box(f"scalloped_velvet_arm_{sx}", 100, 620, 180), *VELVET), x=sx * 340, y=-40, z=460)
        parts.append(arm)

    return s3d.assembly("lounge_chair_scalloped", *parts)
