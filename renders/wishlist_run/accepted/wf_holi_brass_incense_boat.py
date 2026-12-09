"""Sculpted brass boat incense burner with three glowing agarbatti sticks."""
import sand3d as s3d

BRASS = ("brass", "#D6A84A")
EMBER = ("light", "#FF7326")

WIDTH = 320
DEPTH = 110
HEIGHT = 120


def build():
    parts = []
    # Curved brass hull seated at z=0
    hull_profile = s3d.poly([
        (-160, 0),
        (-140, 36),
        (-80, 52),
        (0, 58),
        (80, 52),
        (140, 36),
        (160, 0),
    ])
    hull = s3d.extrude("boat_hull", hull_profile, 110)
    hull = s3d.at(hull, rx=90, y=55)
    parts.append(s3d.material(hull, *BRASS))

    # Three glowing agarbatti sticks rising to z=120
    with s3d.facets(6):
        for i, sx in enumerate((-48, 0, 48)):
            stick = s3d.at(
                s3d.material(s3d.cylinder(f"agarbatti_{i}", 10, 68), *EMBER),
                x=sx,
                y=0,
                z=52,
            )
            parts.append(stick)

    return s3d.assembly("wf_holi_brass_incense_boat", *parts)
