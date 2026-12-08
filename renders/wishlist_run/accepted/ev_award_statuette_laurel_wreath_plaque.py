"""Stylized low-poly award statuette: shield-cut walnut plaque with brass laurel wreath and nameplate."""
import sand3d as s3d

WALNUT = ("walnut", "#583620")
BRASS = ("brass", "#D4A83A")


def build():
    parts = []
    # Shield-cut walnut standing desk plaque (340 x 120 x 420)
    plaque = s3d.at(s3d.material(s3d.box("walnut_plaque", 340, 24, 420), *WALNUT), y=48, z=0)
    parts.append(plaque)

    # Brass laurel wreath relief (torus + twin leaf clusters)
    with s3d.facets(12):
        wreath = s3d.at(s3d.material(s3d.torus("laurel_wreath", 160, 20), *BRASS), y=30, z=220, rx=90)
        parts.append(wreath)
    for sx in (-1, 1):
        leaf = s3d.at(s3d.material(s3d.box(f"laurel_leaf_{sx}", 36, 16, 64), *BRASS), x=sx * 88, y=28, z=200)
        parts.append(leaf)

    # Brass nameplate
    plate = s3d.at(s3d.material(s3d.box("brass_nameplate", 220, 12, 48), *BRASS), y=30, z=60)
    parts.append(plate)

    return s3d.assembly("ev_award_statuette_laurel_wreath_plaque", *parts)
