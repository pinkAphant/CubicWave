"""Executive leather-wrapped pod stick with brass endcaps and stitched spine seam."""
import sand3d as s3d

LEATHER = ("leather", "#6A422C")
BRASS = ("brass", "#C49C42")
DARK = ("plastic", "#1E2024")
THREAD = ("fabric", "#D4C4A8")

DIAMETER = 20
HEIGHT = 116


def build():
    parts = []
    with s3d.facets(12):
        # Brass bottom endcap (z=0..10)
        bottom_cap = s3d.at(
            s3d.material(s3d.cylinder("brass_bottom_cap", 20, 10), *BRASS),
            z=0,
        )
        # Leather wrap body (z=10..96)
        leather_body = s3d.at(
            s3d.material(s3d.cylinder("leather_wrap_body", 20, 86), *LEATHER),
            z=10,
        )
        # Brass top endcap (z=96..106)
        top_cap = s3d.at(
            s3d.material(s3d.cylinder("brass_top_cap", 20, 10), *BRASS),
            z=96,
        )
        parts.extend([bottom_cap, leather_body, top_cap])

    # Mouthpiece (z=106..116)
    with s3d.facets(8):
        mouthpiece = s3d.at(
            s3d.material(s3d.cylinder("plastic_mouthpiece", 12, 10), *DARK),
            z=106,
        )
        parts.append(mouthpiece)

    # Stitched spine seam along +Y
    for idx, sz in enumerate((22, 42, 62, 82)):
        stitch = s3d.at(
            s3d.material(s3d.box(f"spine_stitch_{idx}", 4, 4, 10), *THREAD),
            y=8,
            z=sz,
        )
        parts.append(stitch)

    return s3d.assembly("vape_pen_leather_wrap", *parts)
