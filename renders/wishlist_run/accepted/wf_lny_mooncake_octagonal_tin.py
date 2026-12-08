"""Octagonal lacquered red mooncake gift tin with brass medallion and four golden pastries."""
import sand3d as s3d

WIDTH = 300
DEPTH = 300
HEIGHT = 120

RED_LACQUER = ("painted_metal", "#B51C1C")
BRASS = ("brass", "#E0B341")
GOLDEN_PASTRY = ("oak", "#D99B42")


def build():
    parts = []
    with s3d.facets(8):
        tin_base = s3d.at(
            s3d.material(s3d.cylinder("octagonal_tin_base", WIDTH, 84), *RED_LACQUER),
            z=0,
        )
        tin_lid = s3d.at(
            s3d.material(s3d.cylinder("octagonal_tin_lid", WIDTH, 24), *RED_LACQUER),
            z=84,
        )
        medallion = s3d.at(
            s3d.material(s3d.cylinder("brass_lid_medallion", 140, 12), *BRASS),
            z=108,
        )
        parts.extend([tin_base, tin_lid, medallion])

    with s3d.facets(6):
        for idx, (mx, my) in enumerate(((-55, -55), (55, -55), (-55, 55), (55, 55))):
            pastry = s3d.at(
                s3d.material(s3d.cylinder(f"golden_pastry_{idx + 1}", 76, 24), *GOLDEN_PASTRY),
                x=mx,
                y=my,
                z=84,
            )
            parts.append(pastry)

    return s3d.assembly("wf_lny_mooncake_octagonal_tin", *parts)
