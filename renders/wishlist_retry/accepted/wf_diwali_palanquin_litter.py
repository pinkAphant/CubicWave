"""Gilded festival palanquin carriage with domed silk canopy."""
import sand3d as s3d

WALNUT = ("walnut", "#4E2F1D")
RED_SILK = ("fabric", "#D92525")
BRASS = ("brass", "#D9AC3C")

POLE_LEN = 2100
POLE_W = 68
POLE_H = 68


def build():
    parts = []
    # Twin walnut carrying poles at z=0..68
    for side, sy in (("front", -1), ("back", 1)):
        pole = s3d.at(
            s3d.material(s3d.box(f"carrying_pole_{side}", POLE_LEN, POLE_W, POLE_H), *WALNUT),
            x=0,
            y=sy * 456,
            z=0,
        )
        parts.append(pole)

    # Cross beams connecting poles at z=68..128
    for side, sx in (("left", -1), ("right", 1)):
        cross = s3d.at(
            s3d.material(s3d.box(f"cross_beam_{side}", 90, 980, 60), *WALNUT),
            x=sx * 620,
            y=0,
            z=68,
        )
        parts.append(cross)

    # Carriage seat box at z=128..520
    seat_box = s3d.at(
        s3d.material(s3d.box("palanquin_seat_box", 1160, 780, 392), *WALNUT),
        x=0,
        y=0,
        z=128,
    )
    parts.append(seat_box)

    # Four corner posts at z=520..1340
    for ix, sx in enumerate((-1, 1)):
        for iy, sy in enumerate((-1, 1)):
            post = s3d.at(
                s3d.material(s3d.box(f"canopy_post_{ix}_{iy}", 56, 56, 820), *WALNUT),
                x=sx * 550,
                y=sy * 360,
                z=520,
            )
            parts.append(post)

    # Red silk canopy roof at z=1340..1520
    canopy_roof = s3d.at(
        s3d.material(s3d.box("silk_canopy_roof", 1240, 920, 180), *RED_SILK),
        x=0,
        y=0,
        z=1340,
    )
    parts.append(canopy_roof)

    # Brass corner finials at z=1520..1650
    for ix, sx in enumerate((-1, 1)):
        for iy, sy in enumerate((-1, 1)):
            finial = s3d.at(
                s3d.material(s3d.box(f"brass_finial_{ix}_{iy}", 44, 44, 130), *BRASS),
                x=sx * 580,
                y=sy * 420,
                z=1520,
            )
            parts.append(finial)

    return s3d.assembly("wf_diwali_palanquin_litter", *parts)
