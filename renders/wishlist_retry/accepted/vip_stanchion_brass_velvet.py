"""Weighted dome-base brass VIP crowd stanchion with velvet rope section."""
import sand3d as s3d

BRASS = ("brass", "#C9A24B")
VELVET = ("velvet", "#A82438")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.dome("weighted_dome_base", 320, 80), *BRASS))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stanchion_post", 48, 820), *BRASS), z=80))
        parts.append(s3d.at(s3d.material(s3d.sphere("ball_finial", 80), *BRASS), z=880))
        parts.append(s3d.at(s3d.material(s3d.cylinder("velvet_rope_section", 36, 320), *VELVET), x=0, y=0, z=700, ry=90))
    return s3d.assembly("vip_stanchion_brass_velvet", *parts)
