"""Rooftop industrial concrete_tar weathervane cupola seated at z=0."""
import sand3d as s3d

TAR = ("concrete", "#525457")
GALV = ("brushed_steel", "#A8B0B6")
DARK = ("painted_metal", "#24282C")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cupola_base", 900, 120), *TAR), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cupola_drum", 620, 620), *TAR), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cupola_cornice", 760, 80), *GALV), z=740))
        parts.append(s3d.at(s3d.material(s3d.cone("cupola_roof", 820, 420, d2=60), *GALV), z=820))
        parts.append(s3d.at(s3d.material(s3d.cylinder("vane_mast", 36, 520), *DARK), z=1240))
        parts.append(s3d.at(s3d.material(s3d.box("vane_cross_ns", 320, 28, 28), *DARK), z=1480))
        parts.append(s3d.at(s3d.material(s3d.box("vane_cross_ew", 28, 320, 28), *DARK), z=1480))
        parts.append(s3d.at(s3d.material(s3d.box("vane_arrow", 420, 20, 120), *DARK), x=120, z=1730))
    return s3d.assembly("roof_tar_weathervane_cupola", *parts)
