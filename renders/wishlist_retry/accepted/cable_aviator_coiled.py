"""Coiled keyboard aviator cable with knurled GX16 barrel connector."""
import sand3d as s3d

FABRIC = ("fabric", "#4A88B8")
CHROME = ("chrome", "#D6DCE2")


def build():
    # Tight spiral fabric coil (140 mm long, 36 mm dia, 6 turns)
    with s3d.facets(8):
        coil = s3d.wire(
            "fabric_coil",
            [
                (0, 0, 18),
                (25, 0, 18),
                (40, 18, 18),
                (55, -18, 18),
                (70, 18, 18),
                (85, -18, 18),
                (100, 18, 18),
                (115, -18, 18),
                (130, 18, 18),
                (145, 0, 18),
                (170, 0, 18),
            ],
            d=10,
        )
    coil = s3d.material(coil, *FABRIC)

    # Knurled chrome GX16 barrel connector (90 mm long along +X, reaching x=240)
    with s3d.facets(12):
        barrel = s3d.at(
            s3d.material(s3d.cylinder("gx16_barrel", 24, 66), *CHROME),
            x=170,
            y=0,
            z=18,
            ry=90,
        )
        knurl = s3d.at(
            s3d.material(s3d.cylinder("gx16_knurl", 28, 24), *CHROME),
            x=210,
            y=0,
            z=18,
            ry=90,
        )
        tip = s3d.at(
            s3d.material(s3d.cone("gx16_tip", 24, 14, d2=16), *CHROME),
            x=226,
            y=0,
            z=18,
            ry=90,
        )

    return s3d.assembly("cable_aviator_coiled", coil, barrel, knurl, tip)
