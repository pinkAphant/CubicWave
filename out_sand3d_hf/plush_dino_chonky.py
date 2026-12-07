"""Adorable chonky standing plush dinosaur."""
import sand3d as s3d

SAGE = ("velvet", "#6C9E72")
CREAM = ("fabric", "#EFE8D6")
MUSTARD = ("velvet", "#E3B23C")
EYE_DARK = ("plastic", "#1B1D20")


def build():
    parts = []

    with s3d.facets(8):
        # Two wide flat feet at z=0
        for side, sx in (("l", -54), ("r", 54)):
            foot = s3d.at(
                s3d.material(s3d.cylinder(f"dino_foot_{side}", 66, 36), *SAGE),
                x=sx,
                y=-32,
                z=0,
            )
            parts.append(foot)

        # Egg-shaped chonky body + stubby rear tail touching z=0
        body = s3d.material(
            s3d.loft(
                "dino_chonky_body",
                s3d.at(s3d.circle(124), x=0, y=-10, z=28),
                s3d.at(s3d.circle(180), x=0, y=-10, z=95),
                s3d.at(s3d.circle(144), x=0, y=-10, z=165),
                s3d.at(s3d.circle(96), x=0, y=-10, z=205),
            ),
            *SAGE,
        )
        tail = s3d.material(
            s3d.loft(
                "dino_stubby_tail",
                s3d.at(s3d.circle(86), x=0, y=30, z=72),
                s3d.at(s3d.circle(48), x=0, y=108, z=34),
                s3d.at(s3d.circle(24), x=0, y=162, z=12),
            ),
            *SAGE,
        )
        belly = s3d.at(
            s3d.material(s3d.dome("cream_belly_patch", 126, 34), *CREAM),
            x=0,
            y=-74,
            z=102,
            rx=90,
        )
        head = s3d.at(
            s3d.material(s3d.sphere("dino_head", 132), *SAGE),
            x=0,
            y=-42,
            z=148,
        )
        snout = s3d.at(
            s3d.material(s3d.sphere("dino_snout", 86), *SAGE),
            x=0,
            y=-92,
            z=162,
        )
        parts.extend([body, tail, belly, head, snout])

    # Tiny stubby front arms (span ±110 = 220 mm) & dark bead eyes
    with s3d.facets(6):
        for side, sx in (("l", -1), ("r", 1)):
            arm = s3d.at(
                s3d.material(s3d.cylinder(f"dino_arm_{side}", 34, 52), *SAGE),
                x=sx * 61,
                y=-50,
                z=122,
                ry=sx * 45,
            )
            eye = s3d.at(
                s3d.material(s3d.sphere(f"dino_eye_{side}", 18), *EYE_DARK),
                x=sx * 44,
                y=-86,
                z=222,
            )
            parts.extend([arm, eye])

    # Row of 5 chunky mustard velvet triangular dorsal back plates
    for idx, (py, pz, ang) in enumerate((
        (-12, 242, 15),
        (36, 200, 35),
        (60, 146, 52),
        (80, 50, 65),
        (124, 24, 75),
    )):
        plate = s3d.at(
            s3d.material(s3d.box(f"dorsal_plate_{idx}", 18 - idx, 32, 34), *MUSTARD),
            x=0,
            y=py,
            z=pz,
            rx=-ang,
        )
        parts.append(plate)

    return s3d.assembly("plush_dino_chonky", *parts)
