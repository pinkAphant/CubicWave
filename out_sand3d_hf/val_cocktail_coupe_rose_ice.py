import sand3d as s3d

WIDTH = 110
DEPTH = 110
HEIGHT = 175
GLASS = ("glass", "#e6f4f8")
BLUSH = ("glass", "#f472b6")
PETAL = ("velvet", "#be123c")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("coupe_foot", 82, 8), *GLASS), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("coupe_stem", 12, 87), *GLASS), z=8))
        bowl_profile = s3d.poly([(6, 0), (35, 24), (55, 65), (55, 75), (49, 75), (47, 65), (30, 30), (6, 10)])
        parts.append(s3d.at(s3d.material(s3d.revolve("hollow_coupe_bowl", bowl_profile), *GLASS), z=95))
        parts.append(s3d.at(s3d.material(s3d.cone("blush_cocktail", 68, 35, d2=98), *BLUSH), z=120))
        parts.append(s3d.at(s3d.material(s3d.cone("rose_ice_center", 18, 34, d2=10), *GLASS), z=141))
        parts.append(s3d.at(s3d.material(s3d.cone("rose_ice_left_petal", 28, 20, d2=14), *GLASS), x=-10, z=155))
        parts.append(s3d.at(s3d.material(s3d.cone("rose_ice_right_petal", 28, 20, d2=14), *GLASS), x=10, y=4, z=155))
    petal = s3d.extrude("dried_rose_petal", s3d.poly([(-20, -8), (-8, -14), (12, -10), (22, 0), (10, 10), (-10, 12)]), 10)
    parts.append(s3d.at(s3d.material(petal, *PETAL), x=25, y=0, z=155, ry=15))
    return s3d.assembly("val_cocktail_coupe_rose_ice", *parts)
