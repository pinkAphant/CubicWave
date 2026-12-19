"""Mongolian chimney brass hotpot on a tripod brazier."""
import sand3d as s3d

BRASS = ("brass", "#D6A84A")


def build():
    parts = []
    with s3d.facets(8):
        for i in range(3):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"brazier_leg_{i}", 26, 120), *BRASS),
                                y=-110, z=0, rx=-14, rz=i * 120))
        parts.append(s3d.at(s3d.material(s3d.cone("ring_moat_bowl", 220, 120, d2=340), *BRASS), z=100))
        parts.append(s3d.at(s3d.material(s3d.cone("chimney_flue", 120, 190, d2=64), *BRASS), z=120))
    return s3d.assembly("wf_lny_brass_hotpot_cauldron", *parts)
