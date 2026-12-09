"""Classic V-cone glass martini glass seated at z=0 with gin and olive pick."""
import sand3d as s3d

GLASS = ("glass", "#e0f2f6")
GIN = ("water", "#d4eef2")
OLIVE = ("pine", "#b8945c")
PICK = ("brushed_steel", "#c8d0d8")


def build():
    with s3d.facets(12):
        # Hollowed glass V-cone bowl (d=108, h=168)
        outer_cone = s3d.at(s3d.cone("martini_cone_outer", 108, 104, d2=12), z=64)
        inner_cone = s3d.at(s3d.cone("martini_cone_inner", 88, 96, d2=8), z=72)
        bowl = s3d.at(s3d.material(s3d.cut(outer_cone, inner_cone), *GLASS), z=0)

        # Clear liquid gin fill inside bowl
        gin = s3d.at(s3d.material(s3d.cone("martini_gin", 76, 56, d2=96), *GIN), z=72)

        # Flared glass stem and foot
        foot = s3d.at(s3d.material(s3d.cylinder("martini_foot", 84, 10), *GLASS), z=0)
        stem = s3d.at(s3d.material(s3d.cylinder("martini_stem", 12, 60), *GLASS), z=10)

    # Brushed steel cocktail pick skewering two green olives across the rim
    with s3d.facets(6):
        pick_shaft = s3d.at(
            s3d.material(s3d.cylinder("cocktail_pick_shaft", 10, 118), *PICK),
            x=-59, y=0, z=128, ry=90,
        )
        olive_l = s3d.at(s3d.material(s3d.sphere("olive_left", 22), *OLIVE), x=-22, y=0, z=117)
        olive_r = s3d.at(s3d.material(s3d.sphere("olive_right", 22), *OLIVE), x=22, y=0, z=117)

    return s3d.assembly("glass_martini_olive", bowl, gin, foot, stem, pick_shaft, olive_l, olive_r)
