"""Lotus-petal brass diya oil lamp with 8 flared petals and central flame."""
import math
import sand3d as s3d

BRASS = ("brass", "#D6A84A")
FLAME = ("light", "#FFAE33")


def build():
    parts = []
    with s3d.facets(8):
        # Turned pedestal base seated at z=0
        pedestal = s3d.at(
            s3d.material(s3d.cylinder("lotus_pedestal_base", 104, 22), *BRASS),
            z=0,
        )
        stem = s3d.at(
            s3d.material(s3d.cylinder("lotus_pedestal_stem", 48, 24), *BRASS),
            z=22,
        )
        parts.extend([pedestal, stem])

        # 8-petal flared brass cup (outer ring)
        for i in range(8):
            ang = i * 45
            rad = 62
            px = int(round(rad * math.cos(math.radians(ang))))
            py = int(round(rad * math.sin(math.radians(ang))))
            petal = s3d.at(
                s3d.material(s3d.cylinder(f"lotus_petal_{i}", 44, 34), *BRASS),
                x=px,
                y=py,
                z=46,
                rx=14,
                rz=ang,
            )
            parts.append(petal)

        # Central cup bowl & glowing flame
        cup = s3d.at(
            s3d.material(s3d.cylinder("lotus_central_cup", 96, 36), *BRASS),
            z=44,
        )
        flame = s3d.at(
            s3d.material(s3d.cone("lotus_flame", 22, 36, d2=4), *FLAME),
            z=60,
        )
        parts.extend([cup, flame])

    return s3d.assembly("wf_diwali_diya_brass_lotus", *parts)
