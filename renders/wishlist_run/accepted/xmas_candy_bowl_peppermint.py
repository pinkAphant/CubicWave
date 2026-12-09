"""Cut-crystal star bowl heaped with red-and-white peppermint discs."""
import math
import sand3d as s3d

GLASS = ("glass", "#e6f4f8")
RED = ("plastic", "#dc2626")
WHITE = ("plastic", "#f8fafc")


def star_pts(r_outer, r_inner, n=5):
    pts = []
    for i in range(n * 2):
        r = r_outer if i % 2 == 0 else r_inner
        a = math.radians(90 + i * 180 // n)
        pts.append((round(r * math.cos(a)), round(r * math.sin(a))))
    return pts


def build():
    parts = []
    with s3d.facets(8):
        # Star-faceted glass bowl: 10-point star profile, hollowed cavity
        outer = s3d.extrude("star_bowl_outer", s3d.poly(star_pts(92, 52)), 62)
        inner = s3d.at(s3d.extrude("star_bowl_cavity", s3d.poly(star_pts(76, 40)), 50), z=12)
        bowl = s3d.cut(outer, inner)
        parts.append(s3d.material(s3d.at(bowl, z=0), *GLASS))

        # 14 wrapped peppermint discs heaped in the bowl
        for i in range(14):
            if i < 8:
                r = 42
                a = math.radians(i * 45)
                x, y, z = (round(r * math.cos(a)), round(r * math.sin(a)), 52)
            elif i < 13:
                r = 22
                a = math.radians((i - 8) * 90)
                x, y, z = (round(r * math.cos(a)), round(r * math.sin(a)), 68)
            else:
                x, y, z = (0, 0, 84)
            disc = s3d.cylinder(f"peppermint_disc_{i}", 26, 10)
            parts.append(s3d.material(s3d.at(disc, x=x, y=y, z=z), *(RED if i % 2 == 0 else WHITE)))

    return s3d.assembly("xmas_candy_bowl_peppermint", *parts)
