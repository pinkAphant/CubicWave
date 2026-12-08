"""Ceramic ginger-jar bedside lamp with brass foot ring and pleated drum shade."""
import sand3d as s3d

WIDTH = 245
DEPTH = 245
HEIGHT = 420

BRASS = ("brass", "#D6B04A")
CERAMIC = ("ceramic", "#3A6B8C")
FABRIC = ("fabric", "#F2ECE0")


def build():
    parts = []
    with s3d.facets(20):
        # Brass foot ring seated flush at z=0
        foot_ring = s3d.at(
            s3d.material(s3d.cylinder("brass_foot_ring", 110, 18), *BRASS),
            z=0,
        )
        parts.append(foot_ring)

        # Glazed ceramic ginger-jar belly (z=18..220)
        belly = s3d.at(
            s3d.material(s3d.cylinder("ceramic_ginger_jar_belly", 180, 202), *CERAMIC),
            z=18,
        )
        parts.append(belly)

        # Brass neck collar (z=220..240)
        neck = s3d.at(
            s3d.material(s3d.cylinder("brass_neck_collar", 72, 20), *BRASS),
            z=220,
        )
        parts.append(neck)

        # Pleated fabric drum shade (z=240..404)
        shade = s3d.at(
            s3d.material(s3d.cylinder("pleated_fabric_drum_shade", WIDTH, 164), *FABRIC),
            z=240,
        )
        parts.append(shade)

        # Brass finial (z=404..420)
        finial = s3d.at(
            s3d.material(s3d.cylinder("brass_top_finial", 36, 16), *BRASS),
            z=404,
        )
        parts.append(finial)

    return s3d.assembly("lamp_ginger_jar_pleated", *parts)
