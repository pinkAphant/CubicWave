"""Illuminated star-spangled marquee arch with truss uprights and glowing stars."""
import sand3d as s3d

METAL = ("painted_metal", "#2452B8")
WHITE = ("light", "#FFFFFF")
RED = ("light", "#FF3838")
BLUE = ("light", "#3882FF")


def build():
    parts = []
    for side, sx in [("left", -875), ("right", 875)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"truss_foot_{side}", 200, 340, 40), *METAL), x=sx, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"truss_upright_{side}", 100, 100, 1950), *METAL), x=sx, z=40))
        parts.append(s3d.at(s3d.material(s3d.box(f"truss_cap_{side}", 160, 160, 40), *METAL), x=sx, z=1990))

    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.torus("marquee_arch", 1750, 80), *METAL), z=1275, rx=90))
        parts.append(s3d.at(s3d.material(s3d.sphere("crown_star", 180), *WHITE), z=1970))
        for i, (sx, sz, mat) in enumerate([
            (-875, 1275, RED), (-618, 1892, BLUE), (0, 2150, WHITE),
            (618, 1892, BLUE), (875, 1275, RED),
        ]):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"marquee_bulb_{i}", 120), *mat), x=sx, z=sz))

    return s3d.assembly("sd_bunting_arch_star_light_marquee_arch", *parts)
