"""Galvanized party beverage tub on folding X-stand seated at z=0."""
import math
import sand3d as s3d

STEEL = ("steel", "#262A30")
TUB = ("steel", "#A8B2BC")
ICE = ("glass", "#D8F0F8")
BOTTLE_MATS = [
    ("glass", "#2E7D4F"),
    ("glass", "#B8342A"),
    ("glass", "#D49A28"),
    ("glass", "#2A68B8"),
]


def build():
    parts = []
    # Folding X-stand legs (z=0..560)
    with s3d.facets(6):
        for i, (sx, sy) in enumerate([(-1, -1), (1, -1), (-1, 1), (1, 1)]):
            parts.append(
                s3d.at(
                    s3d.material(s3d.cylinder(f"stand_leg_{i}", 24, 620), *STEEL),
                    x=sx * 140,
                    y=sy * 140,
                    z=0,
                    rx=13 * sy,
                    ry=-13 * sx,
                )
            )

    # Flared galvanized ice tub (z=520..840)
    with s3d.facets(12):
        tub_outer = s3d.at(
            s3d.material(s3d.cone("ice_tub_outer", 340, 320, d2=560), *TUB),
            z=520,
        )
        tub_cut = s3d.at(
            s3d.cone("ice_tub_cut", 300, 300, d2=520),
            z=545,
        )
        tub = s3d.cut(tub_outer, tub_cut)
        parts.append(tub)

        # Ice fill and 12 colorful bottles
        ice_fill = s3d.at(
            s3d.material(s3d.cylinder("ice_fill", 480, 180), *ICE),
            z=550,
        )
        parts.append(ice_fill)

        for i in range(12):
            ang = i * (2 * math.pi / 12)
            bx = int(round(160 * math.cos(ang)))
            by = int(round(160 * math.sin(ang)))
            mat = BOTTLE_MATS[i % len(BOTTLE_MATS)]
            with s3d.facets(4):
                parts.append(
                    s3d.at(
                        s3d.material(s3d.cylinder(f"bottle_{i}", 56, 220), *mat),
                        x=bx,
                        y=by,
                        z=690,
                    )
                )

    return s3d.assembly("sd_ice_cooler_barrel_ice_tub_stand", *parts)
