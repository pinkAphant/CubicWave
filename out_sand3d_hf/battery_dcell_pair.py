"""Two upright chunky D-cell batteries with contrasting sleeves and terminals."""
import sand3d as s3d

WIDTH = 68
DEPTH = 34
HEIGHT = 62
CELL_D = 34
BASE_H = 10
SLEEVE_H = 46
NIB_H = 10

SLEEVE = ("painted_metal", "#2B3A6B")
BRASS = ("brass", "#D4AA46")
CHROME = ("chrome", "#CFD5DC")


def build():
    parts = []
    for index, x in enumerate((-17, 17), 1):
        with s3d.facets(8):
            base = s3d.at(s3d.material(s3d.cylinder(f"dcell_{index}_chrome_base", CELL_D, BASE_H), *CHROME), x=x, z=0)
        with s3d.facets(18):
            sleeve = s3d.at(s3d.material(s3d.cylinder(f"dcell_{index}_blue_sleeve", CELL_D, SLEEVE_H), *SLEEVE), x=x, z=10)
        nib = s3d.at(s3d.material(s3d.box(f"dcell_{index}_brass_positive_nib", 10, 10, NIB_H), *BRASS), x=x, z=56)
        parts.extend([base, sleeve, nib])
    return s3d.assembly("battery_dcell_pair", *parts)
