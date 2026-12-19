"""220x320x240 mm Venetian long-beaked carnival mask on stand seated at z=0: ceramic gilded mask with black velvet trim and brass filigree."""
import sand3d as s3d

CERAMIC = ("ceramic", "#F2EBE0")
VELVET = ("velvet", "#1E1E22")
BRASS = ("brass", "#D6A84A")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.cylinder("mask_stand_base", 120, 20), *BRASS))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mask_stand_post", 24, 120), *BRASS), z=20))
        parts.append(s3d.at(s3d.material(s3d.sphere("mask_face", 190), *CERAMIC), y=10, z=50))
        parts.append(s3d.at(s3d.material(s3d.cone("mask_beak", 90, 150, d2=16), *CERAMIC), y=-70, z=100, rx=90))
        parts.append(s3d.at(s3d.material(s3d.box("velvet_trim", 220, 20, 30), *VELVET), y=-60, z=190))
        parts.append(s3d.at(s3d.material(s3d.box("filigree_brow", 160, 16, 16), *BRASS), y=-82, z=170))
    return s3d.assembly("wf_euro_venetian_plague_mask", *parts)
