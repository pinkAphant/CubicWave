"""Crimped-crust pumpkin pie with one lifted slice, 255 x 255 x 55 mm."""
import sand3d as s3d

ALUMINIUM = ("aluminium", "#d0d5dc")
OAK = ("oak", "#d97706")
SNOW = ("snow", "#faf7f2")


def build():
    parts = []
    with s3d.facets(8):
        tin = s3d.at(s3d.material(s3d.cylinder("fluted_pie_tin", 255, 22), *ALUMINIUM), z=0)
        parts.append(tin)
        pie = s3d.at(s3d.material(s3d.cylinder("spiced_custard_pie", 235, 28), *OAK), z=22)
        parts.append(pie)
        for i in range(7):
            import math
            a = i * 2 * math.pi / 7
            x = round(82 * math.cos(a))
            y = round(82 * math.sin(a))
            rosette = s3d.at(s3d.material(s3d.sphere(f"whipped_cream_rosette_{i}", 24), *SNOW), x=x, y=y, z=42)
            parts.append(rosette)
        slice_profile = s3d.poly([(0, 0), (105, 0), (0, 105)])
        slice_pie = s3d.at(s3d.material(s3d.extrude("plated_pumpkin_slice", slice_profile, 28), *OAK), x=127, y=-127, z=0)
        parts.append(slice_pie)
    return s3d.assembly("thx_pumpkin_pie_tin_sliced", *parts)
