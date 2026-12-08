"""Faceted origami-folded paper lantern bedside lamp on cross-slotted oak base."""
import sand3d as s3d

OAK = ("oak", "#9A6E40")
PAPER = ("light", "#FFF0D4")


def build():
    parts = []
    # Cross-slotted oak base seated at z=0
    base_x = s3d.at(s3d.material(s3d.box("oak_base_x", 195, 48, 24), *OAK), z=0)
    base_y = s3d.at(s3d.material(s3d.box("oak_base_y", 48, 195, 24), *OAK), z=0)
    parts.extend([base_x, base_y])

    # Glowing oak stem
    with s3d.facets(8):
        stem = s3d.at(s3d.material(s3d.cylinder("oak_stem", 28, 105), *OAK), z=24)
        parts.append(stem)

        # Faceted origami-folded paper lantern shade (z=120..285)
        shade = s3d.at(
            s3d.material(s3d.cone("origami_paper_shade", 195, 165, d2=115), *PAPER),
            z=120,
        )
        parts.append(shade)

    return s3d.assembly("lamp_origami_paper", *parts)
