"""Pierced-brass Moroccan 12-point star lantern with a glowing warm core."""
import math
import sand3d as s3d

BRASS = ("brass", "#D6A84A")
LIGHT = ("light", "#FFAA33")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_base", 220, 28), *BRASS), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_light_core", 120, 220), *LIGHT), z=28))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_crown", 220, 28), *BRASS), z=248))
        parts.append(s3d.at(s3d.material(s3d.cone("lantern_finial", 180, 120, d2=20), *BRASS), z=276))
        parts.append(s3d.at(s3d.material(s3d.sphere("lantern_pommel", 24), *BRASS), z=396))

    for i in range(12):
        deg = i * 30
        rad = math.radians(deg)
        parts.append(s3d.at(s3d.material(s3d.box(f"star_rib_{i}", 16, 16, 220), *BRASS),
                            x=math.cos(rad) * 100, y=math.sin(rad) * 100, z=28, rz=deg))

    return s3d.assembly("wf_carnival_moroccan_star_lantern", *parts)
