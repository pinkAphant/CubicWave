"""Brass apothecary balance scale with walnut drawer base and twin pans."""
import sand3d as s3d

WALNUT = ("walnut", "#52321E")
BRASS = ("brass", "#E2B44C")


def build():
    parts = []
    # Stepped walnut drawer base seated at z=0
    base_low = s3d.at(s3d.material(s3d.box("scale_base_lower", 220, 220, 48), *WALNUT), z=0)
    base_high = s3d.at(s3d.material(s3d.box("scale_base_upper", 180, 180, 36), *WALNUT), z=48)
    parts.extend([base_low, base_high])

    # Central brass pillar and crossbeam
    with s3d.facets(8):
        pillar = s3d.at(s3d.material(s3d.cylinder("scale_pillar", 24, 356), *BRASS), z=84)
        beam = s3d.at(s3d.material(s3d.box("scale_crossbeam", 420, 24, 20), *BRASS), z=420)
        finial = s3d.at(s3d.material(s3d.cone("scale_finial", 36, 24, d2=8), *BRASS), z=440)
        parts.extend([pillar, beam, finial])

    # Twin suspended weighing pans
    with s3d.facets(8):
        for side, px in [("left", -180), ("right", 180)]:
            chain = s3d.at(s3d.material(s3d.cylinder(f"pan_chain_{side}", 8, 120), *BRASS), x=px, z=300)
            pan = s3d.at(s3d.material(s3d.cone(f"weighing_pan_{side}", 110, 36, d2=140), *BRASS), x=px, z=264)
            parts.extend([chain, pan])

    return s3d.assembly("apothecary_scale_weights", *parts)
