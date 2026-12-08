"""Wooden leatherworking stitching pony clamp holding a leather wallet piece."""
import sand3d as s3d

OAK = ("oak", "#B58352")
BRASS = ("brass", "#D9AC3C")
LEATHER = ("leather", "#6E3820")


def build():
    parts = []
    # Base plate seated at z=0
    base = s3d.at(s3d.material(s3d.box("pony_base", 120, 360, 24), *OAK), z=0)
    parts.append(base)

    # Twin curved oak jaws rising from base
    with s3d.facets(8):
        jaw_l = s3d.at(
            s3d.material(s3d.box("pony_jaw_left", 24, 220, 280), *OAK),
            x=-36,
            y=-20,
            z=24,
            ry=-10,
        )
        jaw_r = s3d.at(
            s3d.material(s3d.box("pony_jaw_right", 24, 220, 280), *OAK),
            x=36,
            y=-20,
            z=24,
            ry=10,
        )
        parts.extend([jaw_l, jaw_r])

    # Leather wallet workpiece clamped between jaws
    wallet = s3d.at(
        s3d.material(s3d.box("leather_wallet_piece", 48, 160, 220), *LEATHER),
        x=0,
        y=-20,
        z=40,
    )
    parts.append(wallet)

    # Brass tension wingnut on threaded rod through jaws
    with s3d.facets(8):
        rod = s3d.at(
            s3d.material(s3d.cylinder("tension_rod", 14, 140), *BRASS),
            x=-70,
            y=60,
            z=180,
            ry=90,
        )
        wingnut = s3d.at(
            s3d.material(s3d.cylinder("brass_wingnut", 44, 24), *BRASS),
            x=56,
            y=60,
            z=180,
            ry=90,
        )
        parts.extend([rod, wingnut])

    return s3d.assembly("hobby_leathercraft_stitch_pony", *parts)
