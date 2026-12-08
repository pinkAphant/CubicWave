"""Turned oak wood-sleeved hookah seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#946A42")
GLASS = ("glass", "#D4EEF4")
BRASS = ("brass", "#C29A3E")
LEATHER = ("leather", "#5E3C28")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cone("teardrop_base", 220, 220, d2=110), *GLASS), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("oak_sleeve", 110, 260), *OAK), z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("brass_collar", 124, 24), *BRASS), z=480))
        parts.append(s3d.at(s3d.material(s3d.cone("brass_bowl", 44, 70, d2=90), *BRASS), z=504))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hose", 20, 220), *LEATHER), x=55, z=260, ry=90))
    return s3d.assembly("hookah_wood_sleeve", *parts)
