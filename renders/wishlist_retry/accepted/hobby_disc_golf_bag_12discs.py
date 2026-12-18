"""Backpack disc golf bag open to show a row of 10 colorful driver and putter discs."""
import sand3d as s3d

BAG = ("fabric", "#23262C")
TRIM = ("plastic", "#181B20")
DISC_MATS = [
    ("glossy_plastic", "#FF595E"),
    ("glossy_plastic", "#FFCA3A"),
    ("glossy_plastic", "#42B8FF"),
    ("glossy_plastic", "#42D498"),
]


def build():
    parts = []
    with s3d.facets(8):
        # Backpack body seated at z=0
        parts.append(s3d.at(s3d.material(s3d.cylinder("bag_body", 220, 280), *BAG), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bag_top_rim", 232, 24), *TRIM), z=260))
        # Front shoulder straps
        parts.append(s3d.at(s3d.material(s3d.box("strap_l", 34, 22, 240), *TRIM), x=-62, y=-108, z=24))
        parts.append(s3d.at(s3d.material(s3d.box("strap_r", 34, 22, 240), *TRIM), x=62, y=-108, z=24))

        # Row of 10 colorful driver and putter discs protruding from the open top
        for i in range(10):
            mat = DISC_MATS[i % len(DISC_MATS)]
            dx = -72 + (i % 5) * 36
            dy = -24 + (i // 5) * 48
            dz = 276 + i * 6
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"disc_{i}", 210, 14), *mat), x=dx, y=dy, z=dz))

    return s3d.assembly("hobby_disc_golf_bag_12discs", *parts)
