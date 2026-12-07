"""Snow-flocked frosted Christmas tree with icy blue ornaments (620x620x1500 mm)."""
import math
import sand3d as s3d

BASE = ("painted_metal", "#E6ECF2")
TRUNK = ("bark", "#5C4033")
PINE = ("leaf", "#2B5B4E")
SNOW = ("snow", "#F2F7FA")
ICE = ("glass", "#8ED6FF")
SILVER = ("chrome", "#DCE4EC")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.cylinder("snow_stand", 260, 40), *BASE))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flocked_trunk", 72, 220), *TRUNK), z=40))
        for i, (d1, h, d2, z0) in enumerate([(600, 380, 120, 220), (470, 340, 90, 520), (340, 300, 60, 800), (210, 260, 0, 1050)]):
            parts.append(s3d.at(s3d.material(s3d.cone(f"pine_layer_{i}", d1, h, d2), *PINE), z=z0))
            parts.append(s3d.at(s3d.material(s3d.cone(f"snow_cap_{i}", d1 * 0.92, h * 0.45, d2), *SNOW), z=z0 + h * 0.52))
    with s3d.facets(8):
        for i in range(10):
            ang = i * (2 * math.pi / 10)
            r = 225 - (i % 3) * 55
            z0 = 280 + (i % 3) * 270
            parts.append(s3d.at(s3d.material(s3d.sphere(f"ice_orb_{i}", 38), *(ICE if i % 2 == 0 else SILVER)), x=r * math.cos(ang), y=r * math.sin(ang), z=z0))
    parts.append(s3d.at(s3d.material(s3d.cone("icicle_finial", 36, 150, 0), *ICE), z=1305))
    return s3d.assembly("xmas_tree_snow_flocked", *parts)
