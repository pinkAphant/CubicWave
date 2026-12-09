"""Weighted water-base columns supporting a sweeping 26-sphere pastel balloon arch."""
import math
import sand3d as s3d

PINK = ("plastic", "#ec4899")
BLUE = ("plastic", "#38bdf8")
GOLD = ("plastic", "#d4a843")
WHITE = ("plastic", "#faf7f2")

BALLOON_MATS = [PINK, BLUE, GOLD, WHITE]


def build():
    parts = []
    with s3d.facets(8):
        # Weighted water bases at z=0
        for side, cx in [("left", -830), ("right", 830)]:
            base = s3d.at(
                s3d.material(s3d.cylinder(f"water_base_{side}", 240, 120), *WHITE),
                x=cx,
                y=0,
                z=0,
            )
            parts.append(base)

        # Sweeping 26-sphere balloon cluster arch (13 per side)
        for i in range(13):
            t = i / 12.0
            bx = -830 + round(t * 1660)
            by = round(120 * math.sin(math.pi * t))
            bz = 120 + round(1780 * math.sin(math.pi * t * 0.5))
            dia = 220 if i % 2 == 0 else 180
            mat = BALLOON_MATS[i % len(BALLOON_MATS)]
            balloon = s3d.at(
                s3d.material(s3d.sphere(f"arch_balloon_{i}", dia), *mat),
                x=bx,
                y=by,
                z=bz,
            )
            parts.append(balloon)

    return s3d.assembly("party_balloon_arch_columns", *parts)
