"""Venetian long-beaked carnival mask on stand seated at z=0."""
import sand3d as s3d

CERAMIC = ("ceramic", "#F2EBE0")
VELVET = ("velvet", "#1E2026")
BRASS = ("brass", "#D6A84A")


def build():
    parts = []
    with s3d.facets(10):
        # Stand base seated at z=0
        stand_base = s3d.at(s3d.material(s3d.cylinder("mask_stand_base", 110, 18), *BRASS), z=0)
        stand_post = s3d.at(s3d.material(s3d.cylinder("mask_stand_post", 24, 110), *BRASS), z=18)
        parts.extend([stand_base, stand_post])

        # Mask face shell (220 x 48 x 240)
        face = s3d.at(s3d.material(s3d.box("mask_face", 220, 48, 240), *CERAMIC), y=-24, z=0)
        parts.append(face)

        # Long curved plague beak protruding forward (-Y)
        beak = s3d.at(s3d.material(s3d.wedge("plague_beak", 76, 150, 120), *CERAMIC), y=-99, z=40, rx=180)
        parts.append(beak)

        # Black velvet eye trim & brass filigree brow
        for side, sx in [("left", -56), ("right", 56)]:
            eye_trim = s3d.at(s3d.material(s3d.box(f"eye_trim_{side}", 56, 14, 34), *VELVET), x=sx, y=-52, z=140)
            parts.append(eye_trim)
        brow = s3d.at(s3d.material(s3d.box("brass_filigree_brow", 190, 16, 20), *BRASS), y=-52, z=200)
        parts.append(brow)

    return s3d.assembly("wf_euro_venetian_plague_mask", *parts)
