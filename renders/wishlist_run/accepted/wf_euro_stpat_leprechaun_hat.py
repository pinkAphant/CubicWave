"""Oversized emerald buckled top hat seated at z=0."""
import sand3d as s3d

VELVET = ("velvet", "#1F7A3D")
BAND = ("leather", "#141416")
BRASS = ("brass", "#E2B644")


def build():
    parts = []
    with s3d.facets(12):
        brim = s3d.at(s3d.material(s3d.cylinder("hat_brim", 340, 18), *VELVET), z=0)
        crown = s3d.at(s3d.material(s3d.cone("hat_crown", 210, 272, d2=240), *VELVET), z=18)
        parts.extend([brim, crown])
    band = s3d.at(s3d.material(s3d.cylinder("hat_ribbon_band", 224, 48), *BAND), z=48)
    parts.append(band)
    buckle = s3d.at(s3d.material(s3d.box("hat_brass_buckle", 64, 18, 56), *BRASS), y=-116, z=44)
    parts.append(buckle)
    return s3d.assembly("wf_euro_stpat_leprechaun_hat", *parts)
