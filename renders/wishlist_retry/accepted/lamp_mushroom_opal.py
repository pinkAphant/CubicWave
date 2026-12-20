"""Modernist opal-glass mushroom lamp with seamless milky dome cap."""
import sand3d as s3d

OPAL = ("light", "#FFF4DF")


def build():
    with s3d.facets(12):
        base = s3d.at(s3d.material(s3d.cone("tapered_opal_base", 110, 155, d2=68), *OPAL), z=0)
        cap = s3d.at(s3d.material(s3d.dome("milky_opal_cap", 185, 110), *OPAL), z=155)

    return s3d.assembly("lamp_mushroom_opal", base, cap)
