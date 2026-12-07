"""Round bubble-base glass water pipe with bent neck and marble accents (135x135x290 mm)."""
import sand3d as s3d

GLASS = ("glass", "#E6F4FA")
PURPLE = ("glass", "#9B59B6")
WATER = ("water", "#A8E6FA")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("bubble_foot", 88, 14), *PURPLE))
        parts.append(s3d.at(s3d.material(s3d.sphere("bubble_chamber", 124), *GLASS), z=12))
        parts.append(s3d.at(s3d.material(s3d.sphere("bubble_water", 104), *WATER), z=18))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lower_neck", 44, 110), *GLASS), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bent_neck", 42, 72), *GLASS), x=-10, z=220, ry=-20))
        parts.append(s3d.at(s3d.material(s3d.torus("bubble_lip", 48, 10), *PURPLE), x=-32, z=282, ry=-20))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bubble_stem", 16, 68), *GLASS), x=38, z=72, ry=45))
    return s3d.assembly("smoke_bong_bubble_base", *parts)
