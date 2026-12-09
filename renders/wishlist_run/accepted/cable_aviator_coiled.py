"""Coiled aviator keyboard cable with knurled GX16 barrel connector."""
import sand3d as s3d

FABRIC = ("fabric", "#4A88B8")
CHROME = ("chrome", "#D6DCE2")


def build():
    with s3d.facets(14):
        coil = s3d.wire(
            "coiled_fabric_cable",
            [(0, 0, 18), (20, 0, 18), (20, 0, 0), (200, 0, 0), (200, 0, 18), (220, 0, 18)],
            12,
        )
        coil = s3d.material(coil, *FABRIC)
        barrel = s3d.at(s3d.cylinder("knurled_gx16_barrel", 24, 20), x=216, z=18, ry=90)
        barrel = s3d.material(barrel, *CHROME)
        knurl = s3d.at(s3d.cylinder("barrel_knurl_ring", 28, 10), x=222, z=18, ry=90)
        knurl = s3d.material(knurl, *CHROME)
        tip = s3d.at(s3d.cylinder("barrel_chrome_tip", 16, 4), x=236, z=18, ry=90)
        tip = s3d.material(tip, *CHROME)
    return s3d.assembly("cable_aviator_coiled", coil, barrel, knurl, tip)
