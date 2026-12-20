"""Luxury gold-trimmed dark-lacquer heart chocolate box with rose blossom badge."""
import sand3d as s3d

LACQUER = ("glossy_plastic", "#241A1C")
BRASS = ("brass", "#D4A23E")
ROSE = ("fabric", "#D82848")

WIDTH = 280
DEPTH = 260
HEIGHT = 90


def build():
    parts = []
    # Dark-lacquer heart shell seated at z=0
    heart_pts = [
        (0, -125),
        (-110, -30),
        (-140, 55),
        (-105, 125),
        (-45, 125),
        (0, 65),
        (45, 125),
        (105, 125),
        (140, 55),
        (110, -30),
    ]
    shell = s3d.at(
        s3d.material(s3d.extrude("heart_shell", s3d.poly(heart_pts), 62), *LACQUER),
        z=0,
    )
    parts.append(shell)

    # Brass bezel rim on top of heart shell
    rim_pts = [
        (x * 0.94, y * 0.94) for x, y in heart_pts
    ]
    bezel = s3d.at(
        s3d.material(s3d.extrude("brass_bezel_rim", s3d.poly(rim_pts), 10), *BRASS),
        z=62,
    )
    parts.append(bezel)

    # Fabric rose blossom badge on top (facets(6) to stay well under tri budget)
    with s3d.facets(6):
        rose_core = s3d.at(
            s3d.material(s3d.cylinder("rose_blossom_badge", 48, 18), *ROSE),
            x=0,
            y=10,
            z=72,
        )
        parts.append(rose_core)

    return s3d.assembly("sd_heart_chocolate_box_gold_lacquer_truffle", *parts)
