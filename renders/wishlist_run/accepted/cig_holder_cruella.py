"""Long 1920s/Vice cigarette holder stem lying at z=0."""
import sand3d as s3d

PLASTIC = ("plastic", "#1E2024")
CHROME = ("chrome", "#C4CCD4")
FABRIC = ("fabric", "#F2EEE4")


def build():
    with s3d.facets(12):
        stem = s3d.at(
            s3d.material(s3d.cylinder("holder_stem", 18, 192), *PLASTIC),
            x=-110,
            z=9,
            ry=90,
        )
        ring = s3d.at(
            s3d.material(s3d.cylinder("cooling_ring", 18, 12), *CHROME),
            x=82,
            z=9,
            ry=90,
        )
        tip = s3d.at(
            s3d.material(s3d.cylinder("cigarette_tip", 16, 26), *FABRIC),
            x=94,
            z=9,
            ry=90,
        )
    return s3d.assembly("cig_holder_cruella", stem, ring, tip)
