"""Folded leather V-tent 'RESERVED' table plaque with brass corner protectors."""
import sand3d as s3d

LEATHER = ("leather", "#282C32")
BRASS = ("brass", "#C49C42")


def build():
    parts = []
    # Folded leather V-tent plaque (148 x 74 x 68)
    front = s3d.at(s3d.material(s3d.box("plaque_front", 148, 10, 68), *LEATHER), y=-22, z=0)
    back = s3d.at(s3d.material(s3d.box("plaque_back", 148, 10, 68), *LEATHER), y=22, z=0)
    parts.extend([front, back])

    # Brass corner protectors at 4 corners
    for sx in (-69, 69):
        for sy in (-27, 27):
            parts.append(
                s3d.at(s3d.material(s3d.box(f"corner_{sx}_{sy}", 10, 20, 14), *BRASS), x=sx, y=sy, z=0)
            )

    return s3d.assembly("caddy_reserved_tent", *parts)
