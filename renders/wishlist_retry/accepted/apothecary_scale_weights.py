"""Brass apothecary balance scale with stepped walnut base and twin hanging pans."""
import sand3d as s3d

WALNUT = ("walnut", "#52321E")
BRASS = ("brass", "#E2B44C")


def build():
    parts = []
    # Stepped walnut drawer base (420 x 220 x 60 at z=0)
    base_bot = s3d.at(s3d.material(s3d.box("base_lower", 420, 220, 34), *WALNUT), z=0)
    base_top = s3d.at(s3d.material(s3d.box("base_upper", 380, 190, 26), *WALNUT), z=34)
    parts.extend([base_bot, base_top])

    # Central brass pillar & crossbeam
    with s3d.facets(8):
        pillar = s3d.at(s3d.material(s3d.cylinder("central_pillar", 28, 360), *BRASS), z=60)
        crossbeam = s3d.at(s3d.material(s3d.box("crossbeam", 380, 20, 20), *BRASS), z=420)
        parts.extend([pillar, crossbeam])

    # Twin suspended weighing pans (spanning x=-210..+210)
    for side, px in [("left", -180), ("right", 180)]:
        with s3d.facets(8):
            chain = s3d.at(s3d.material(s3d.cylinder(f"pan_chain_{side}", 10, 120), *BRASS), x=px, z=300)
            pan = s3d.at(s3d.material(s3d.cone(f"pan_{side}", 120, 34, d2=24), *BRASS), x=px, z=266)
            parts.extend([chain, pan])

    return s3d.assembly("apothecary_scale_weights", *parts)
