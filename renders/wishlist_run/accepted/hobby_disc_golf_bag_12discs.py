"""Backpack disc golf bag open to show a row of 10 colorful driver and putter discs."""
import sand3d as s3d

BAG = ("fabric", "#23262C")
TRIM = ("leather", "#3A2E26")
DISC_MATS = [
    ("glossy_plastic", "#FF595E"),
    ("glossy_plastic", "#FFCA3A"),
    ("glossy_plastic", "#42B8FF"),
    ("glossy_plastic", "#42D498"),
]


def build():
    parts = []
    # Backpack body seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("bag_body", 240, 140, 280), *BAG), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("bag_top_rim", 252, 152, 24), *TRIM), z=268))
    # Front shoulder straps
    for sx in (-72, 72):
        parts.append(s3d.at(s3d.material(s3d.box(f"strap_{sx}", 36, 22, 240), *TRIM), x=sx, y=-78, z=24))
    # Row of 10 colorful driver and putter discs standing upright in the open bag
    with s3d.facets(8):
        for i in range(10):
            dx = -108 + i * 24
            mat = DISC_MATS[i % len(DISC_MATS)]
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"disc_{i}", 170, 18), *mat), x=dx, y=0, z=280, rx=90))

    return s3d.assembly("hobby_disc_golf_bag_12discs", *parts)
