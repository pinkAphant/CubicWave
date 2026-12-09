"""Ornate French Quarter fleur-de-lis cast-iron streetlamp (480x480x2450mm)."""
import sand3d as s3d

STEEL = ("steel", "#22252A")
BRASS = ("brass", "#D8A84E")
GLOW = ("light", "#FFDF99")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("lamp_base", 480, 120), *STEEL))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lamp_col", 110, 1750), *STEEL), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_collar", 220, 40), *BRASS), z=1870))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_glow", 180, 280), *GLOW), z=1910))
        parts.append(s3d.at(s3d.material(s3d.cone("lantern_roof", 320, 180, d2=40), *STEEL), z=2190))
        parts.append(s3d.at(s3d.material(s3d.sphere("fleur_finial", 80), *BRASS), z=2370))
    return s3d.assembly("wf_carnival_mg_fleur_streetlamp", *parts)
