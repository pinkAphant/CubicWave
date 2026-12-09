"""Crooked velvet witch hat with sash and brass buckle."""
import sand3d as s3d

VELVET = ("velvet", "#1E2226")
PURPLE = ("velvet", "#7C3AED")
BRASS = ("brass", "#D4A843")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("floppy_velvet_brim", 340, 18), *VELVET), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("crinkled_bent_cone_crown", 220, 362, d2=24), *VELVET), z=18))
        parts.append(s3d.at(s3d.material(s3d.cylinder("purple_velvet_sash", 226, 48), *PURPLE), z=24))
    parts.append(s3d.at(s3d.material(s3d.box("square_brass_buckle", 64, 18, 64), *BRASS), y=-116, z=18))
    return s3d.assembly("hallow_witch_hat_lighted", *parts)
