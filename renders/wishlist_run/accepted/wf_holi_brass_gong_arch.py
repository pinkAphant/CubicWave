"""Carved rosewood stand with hammered brass temple gong seated at z=0."""
import sand3d as s3d

WALNUT = ("walnut", "#4A2B1A")
BRASS = ("brass", "#D6A84A")


def build():
    parts = []
    # Carved walnut flared arch stand seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("stand_foot_l", 140, 320, 48), *WALNUT), x=-380, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stand_foot_r", 140, 320, 48), *WALNUT), x=380, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stand_post_l", 72, 72, 1120), *WALNUT), x=-380, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("stand_post_r", 72, 72, 1120), *WALNUT), x=380, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("stand_crown", 980, 96, 112), *WALNUT), z=1168))
    # Suspended hammered brass temple gong
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("gong_disc", 520, 28), *BRASS), y=-14, z=620, rx=90))
        parts.append(s3d.at(s3d.material(s3d.dome("gong_boss", 180, 48), *BRASS), y=-28, z=620, rx=90))
    return s3d.assembly("wf_holi_brass_gong_arch", *parts)
