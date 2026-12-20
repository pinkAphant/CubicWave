"""Impossible spiral-passthrough ribbed cone fidget in dual-tone plastic."""
import sand3d as s3d

CYAN = ("plastic", "#42C4E8")
PURPLE = ("plastic", "#9E48D4")


def build():
    parts = []
    with s3d.facets(18):
        # Base flange seated at z=0
        base = s3d.at(s3d.material(s3d.cylinder("base_flange", 56, 10), *CYAN), z=0)
        # Lower cone (z=10..42)
        lower = s3d.at(s3d.material(s3d.cone("lower_cone", 48, 32, d2=26), *PURPLE), z=10)
        # Stepped helical ridge collar (z=42..56)
        collar = s3d.at(s3d.material(s3d.cylinder("spiral_collar", 32, 14), *CYAN), z=42)
        # Upper cone (z=56..78)
        upper = s3d.at(s3d.material(s3d.cone("upper_cone", 26, 22, d2=10), *PURPLE), z=56)
        parts.extend([base, lower, collar, upper])
    return s3d.assembly("fidget_spiral_cone", *parts)
