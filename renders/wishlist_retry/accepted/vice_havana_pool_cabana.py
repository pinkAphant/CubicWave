"""Sunflower and turquoise beachfront pool cabana with louvered sides."""
import sand3d as s3d

YELLOW = ("painted_metal", "#E8B838")
TURQUOISE = ("painted_metal", "#2AB7CA")
CREAM = ("painted_metal", "#F4EFE6")
DARK = ("painted_metal", "#263238")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("cabana_floor", 1800, 1800, 80), *YELLOW), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("louver_back", 1640, 60, 1700), *TURQUOISE), y=820, z=240))
    for sx in (-820, 820):
        parts.append(s3d.at(s3d.material(s3d.box(f"louver_side_{sx}", 60, 1640, 1700), *TURQUOISE), x=sx, z=240))
        for sy in (-820, 820):
            parts.append(s3d.at(s3d.material(s3d.box(f"corner_post_{sx}_{sy}", 100, 100, 2000), *YELLOW), x=sx, y=sy, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("roof_eave", 2200, 2200, 120), *CREAM), z=2000))
    parts.append(s3d.at(s3d.material(s3d.wedge("striped_roof", 2200, 2200, 250), *TURQUOISE), z=2120))
    return s3d.assembly("vice_havana_pool_cabana", *parts)
