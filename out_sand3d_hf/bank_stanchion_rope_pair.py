"""Matched pair of heavy brass bank queue stanchion posts linked by a draped velvet rope."""
import sand3d as s3d

BRASS = ("brass", "#D8A84A")
VELVET = ("velvet", "#8E1C26")


def build():
    parts = []
    with s3d.facets(12):
        for side, px in [("left", -640), ("right", 640)]:
            base = s3d.at(s3d.material(s3d.cone(f"stanchion_base_{side}", 320, 60, d2=100), *BRASS), x=px, y=0, z=0)
            post = s3d.at(s3d.material(s3d.cylinder(f"stanchion_post_{side}", 50, 820), *BRASS), x=px, y=0, z=60)
            finial = s3d.at(s3d.material(s3d.sphere(f"stanchion_finial_{side}", 80), *BRASS), x=px, y=0, z=880)
            parts.extend([base, post, finial])

    # Drooping catenary crimson velvet rope via continuous loft from x=-620 to +620
    pts = [(-620, 810), (-420, 710), (-210, 645), (0, 620), (210, 645), (420, 710), (620, 810)]
    with s3d.facets(8):
        secs = [s3d.at(s3d.circle(34), x=px, y=0, z=pz, ry=90) for px, pz in pts]
        rope = s3d.material(s3d.loft("velvet_rope", *secs), *VELVET)
        clip_l = s3d.at(s3d.material(s3d.cylinder("rope_clip_l", 42, 44), *BRASS), x=-615, y=0, z=810, ry=90)
        clip_r = s3d.at(s3d.material(s3d.cylinder("rope_clip_r", 42, 44), *BRASS), x=615, y=0, z=810, ry=-90)
        parts.extend([rope, clip_l, clip_r])

    return s3d.assembly("bank_stanchion_rope_pair", *parts)
