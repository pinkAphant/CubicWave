"""Stylized low-poly graduation gear with four freestanding marquee numerals."""
import math
import sand3d as s3d

CREAM = ("painted_metal", "#f2ede2")
BULB = ("light", "#ffe898")
BRASS = ("brass", "#d8a84e")

WIDTH = 2600
DEPTH = 420
HEIGHT = 1450


def build():
    parts = []
    with s3d.facets(12):
        # Central low-poly gear ring seated at z=0
        gear_ring = s3d.at(
            s3d.material(s3d.tube("graduation_gear_ring", 1080, 720, 220), *CREAM),
            x=0,
            y=0,
            z=365,
            rx=90,
        )
        parts.append(gear_ring)

        # 8 chunky gear teeth radiating around the ring
        for i in range(8):
            ang = i * 45
            rad = 580
            tx = int(round(rad * math.cos(math.radians(ang))))
            tz = int(round(365 + rad * math.sin(math.radians(ang))))
            tooth = s3d.at(
                s3d.material(s3d.box(f"gear_tooth_{i}", 160, 180, 160), *CREAM),
                x=tx,
                y=0,
                z=tz - 80,
                ry=-ang,
            )
            parts.append(tooth)

        # Four freestanding marquee numeral blocks (2, 0, 2, 6)
        for idx, digit in enumerate([2, 0, 2, 6]):
            dx = -975 + idx * 650
            block = s3d.at(
                s3d.material(s3d.box(f"marquee_numeral_{digit}_{idx}", 420, 120, 420), *CREAM),
                x=dx,
                y=-150,
                z=0,
            )
            parts.append(block)
            for bz in [40, 210, 380]:
                bulb = s3d.at(
                    s3d.material(s3d.box(f"marquee_bulb_{idx}_{bz}", 360, 24, 36), *BULB),
                    x=dx,
                    y=-216,
                    z=bz,
                )
                parts.append(bulb)

    return s3d.assembly("ev_graduation_gear_marquee_class_letters", *parts)
