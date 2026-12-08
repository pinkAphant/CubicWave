"""Tropical lounge brass hookah crowned with a textured pineapple fruit bowl and leaf crown."""
import sand3d as s3d

BRASS = ("brass", "#C49C42")
PINE = ("painted_metal", "#D89C28")
LEAF = ("leaf", "#3C8C48")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("hookah_foot", 210, 24), *BRASS), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("hookah_vase", 140, 260, d2=64), *BRASS), z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hookah_stem", 36, 220), *BRASS), z=284))
        parts.append(s3d.at(s3d.material(s3d.sphere("pineapple_bowl", 150), *PINE), z=490))
    parts.append(s3d.at(s3d.material(s3d.box("pineapple_crown", 24, 24, 60), *LEAF), z=600))
    return s3d.assembly("hookah_pineapple_bowl", *parts)
