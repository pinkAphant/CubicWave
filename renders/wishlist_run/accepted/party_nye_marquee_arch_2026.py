"""Glowing New Year's Eve marquee light arch with '2026' crest."""
import sand3d as s3d

DARK_METAL = ("painted_metal", "#1E2226")
GOLD = ("brass", "#E5B83B")
BULB = ("light", "#FFE45E")
RED = ("painted_metal", "#D42626")


def build():
    parts = []
    # Twin weighted plinths at z=0
    for side, sx in [("left", -780), ("right", 780)]:
        plinth = s3d.at(
            s3d.material(s3d.box(f"marquee_plinth_{side}", 240, 380, 120), *DARK_METAL),
            x=sx,
            z=0,
        )
        parts.append(plinth)

    # Gold-foil balloon & marquee-bulb arch (top at z=1950)
    with s3d.facets(8):
        arch_outer = s3d.at(
            s3d.material(s3d.torus("marquee_arch_outer", 1560, 90), *GOLD),
            z=1170,
            rx=90,
        )
        parts.append(arch_outer)

        for i in range(9):
            import math
            ang = math.pi * (i / 8.0)
            bx = round(780 * math.cos(ang))
            bz = round(1170 + 780 * math.sin(ang))
            bulb = s3d.at(
                s3d.material(s3d.sphere(f"marquee_bulb_{i}", 76), *BULB),
                x=bx,
                y=-45,
                z=bz - 38,
            )
            parts.append(bulb)

    # '2026' crest plaque at top center (z=1830..1950)
    crest = s3d.at(
        s3d.material(s3d.box("crest_2026_plaque", 420, 48, 120), *RED),
        y=-45,
        z=1830,
    )
    parts.append(crest)

    return s3d.assembly("party_nye_marquee_arch_2026", *parts)
