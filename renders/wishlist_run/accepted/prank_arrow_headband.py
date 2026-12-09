"""Gag arrow-through-the-head headband with feathered fletching and chrome tip."""
import sand3d as s3d

HOOP = ("plastic", "#2C3038")
OAK = ("oak", "#9A6E40")
CHROME = ("chrome", "#CFD5DC")
FEATHER = ("plastic", "#E8E2D4")


def build():
    parts = []
    # Curved headband hoop seated at z=0 (165 x 185 x 16)
    with s3d.facets(12):
        hoop = s3d.at(s3d.material(s3d.torus("headband_hoop", 165, 16), *HOOP), z=8)
        parts.append(hoop)

    # Left oak feathered fletching shaft protruding outward (-X)
    shaft = s3d.at(s3d.material(s3d.box("fletching_shaft", 110, 14, 14), *OAK), x=-115, z=8)
    parts.append(shaft)

    # Fletching feathers on left shaft (reaching x=-185)
    for i, fz in enumerate((2, 22)):
        feather = s3d.at(s3d.material(s3d.box(f"fletching_feather_{i}", 42, 10, 28), *FEATHER), x=-164, z=fz)
        parts.append(feather)

    # Right chrome broadhead arrowhead tip protruding outward (+X)
    with s3d.facets(4):
        tip = s3d.at(s3d.material(s3d.cone("chrome_broadhead", 36, 56, d2=4), *CHROME), x=82, z=15, ry=90)
        parts.append(tip)

    return s3d.assembly("prank_arrow_headband", *parts)
