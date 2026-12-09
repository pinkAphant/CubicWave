"""Geometric pyramid-vase glass hookah seated at z=0 (240x240x640mm)."""
import sand3d as s3d

GLASS = ("glass", "#cce8f0")
DARK = ("painted_metal", "#22252A")
BOWL = ("ceramic", "#C43228")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("square_tray", 240, 24), *DARK))
        parts.append(s3d.at(s3d.material(s3d.cone("pyramid_vase", 220, 260, d2=40), *GLASS), z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stem", 36, 320), *DARK), z=284))
        parts.append(s3d.at(s3d.material(s3d.cone("clay_bowl", 44, 56, d2=76), *BOWL), z=604))
    return s3d.assembly("hookah_pyramid_base", *parts)
