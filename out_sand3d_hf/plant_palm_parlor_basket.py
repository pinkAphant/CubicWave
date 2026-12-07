"""Multi-frond indoor Parlor Palm in textured woven belly basket."""
import math
import sand3d as s3d

BASKET = ("pine", "#C09760")
SOIL = ("soil", "#3E2B1E")
LEAF_A = ("leaf", "#367A3D")
LEAF_B = ("leaf", "#458D49")


def build():
    parts = []

    with s3d.facets(12):
        basket = s3d.material(
            s3d.loft(
                "woven_belly_basket",
                s3d.at(s3d.circle(240), z=0),
                s3d.at(s3d.circle(360), z=160),
                s3d.at(s3d.circle(290), z=330),
            ),
            *BASKET,
        )
        soil = s3d.at(
            s3d.material(s3d.cylinder("basket_soil", 272, 24), *SOIL),
            z=296,
        )
        parts.extend([basket, soil])

    # 8 reed-like green stalks unfurling into arching chevron palm fronds (4 cardinal at 0,90,180,270 for 760x760)
    with s3d.facets(6):
        for i in range(8):
            deg = i * 45
            rad = math.radians(deg)
            sx = round(50 * math.cos(rad))
            sy = round(50 * math.sin(rad))
            tip_r = 226 if i % 2 == 0 else 165
            tip_z = 1120 if i % 2 == 0 else 1334
            tx = round(tip_r * math.cos(rad))
            ty = round(tip_r * math.sin(rad))

            stalk = s3d.material(
                s3d.loft(
                    f"palm_stalk_{i}",
                    s3d.at(s3d.circle(16), x=sx, y=sy, z=305),
                    s3d.at(s3d.circle(12), x=tx, y=ty, z=tip_z),
                ),
                *(LEAF_A if i % 2 == 0 else LEAF_B),
            )
            frond = s3d.at(
                s3d.material(
                    s3d.box(f"palm_frond_{i}", 100, 220, 14),
                    *(LEAF_B if i % 2 == 0 else LEAF_A),
                ),
                x=round((tip_r + 54) * math.cos(rad)),
                y=round((tip_r + 54) * math.sin(rad)),
                z=tip_z - 10,
                rx=24,
                rz=round(deg - 90),
            )
            parts.extend([stalk, frond])

    return s3d.assembly("plant_palm_parlor_basket", *parts)
