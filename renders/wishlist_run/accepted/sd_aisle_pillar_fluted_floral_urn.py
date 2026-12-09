"""Fluted wedding aisle column with floral urn seated at z=0 (420x420x1180 mm)."""
import sand3d as s3d

MARBLE = ("marble", "#EAE6DE")
CERAMIC = ("ceramic", "#F4F0E8")
ROSE = ("fabric", "#F4C8D4")
LEAF = ("leaf", "#4E7838")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.cylinder("pedestal_plinth", 420, 90), *MARBLE))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_base_mold", 340, 60), *MARBLE), z=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("fluted_shaft", 240, 620), *MARBLE), z=150))
        parts.append(s3d.at(s3d.material(s3d.cylinder("capital_mold", 340, 70), *MARBLE), z=770))
        parts.append(s3d.at(s3d.material(s3d.cylinder("urn_foot", 180, 60), *CERAMIC), z=840))
        parts.append(s3d.at(s3d.material(s3d.sphere("urn_body", 300), *CERAMIC), z=900))
        parts.append(s3d.at(s3d.material(s3d.cylinder("urn_neck", 140, 90), *CERAMIC), z=1090))
        parts.append(s3d.at(s3d.material(s3d.torus("urn_rim", 170, 24), *CERAMIC), z=1156))
    # roses and ivy overflowing the urn
    with s3d.facets(6):
        for i, (x, y, z) in enumerate(((-70, 0, 1120), (70, 0, 1120), (0, -70, 1120),
                                       (0, 70, 1120), (0, 0, 1150))):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"rose_{i}", 90), *ROSE), x=x, y=y, z=z))
    for i, (x, y) in enumerate(((-120, -60), (120, -60), (-100, 90), (100, 90), (0, -130))):
        parts.append(s3d.at(s3d.material(s3d.box(f"ivy_{i}", 60, 60, 16), *LEAF), x=x, y=y, z=1040))
    return s3d.assembly("sd_aisle_pillar_fluted_floral_urn", *parts)
