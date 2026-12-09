"""Layered fleece flower-petal dog foraging snuffle mat."""
import sand3d as s3d

BASE_FABRIC = ("fabric", "#24A848")
RED = ("fabric", "#FF595E")
YELLOW = ("fabric", "#FFCA3A")
BLUE = ("fabric", "#38B6FF")


def build():
    parts = []
    # Base pad (520 x 520 x 24)
    parts.append(s3d.at(s3d.material(s3d.box("base_pad", 520, 520, 24), *BASE_FABRIC), z=0))

    # Concentric ruffled fleece strips
    with s3d.facets(8):
        for i, (mat, r, h) in enumerate(((RED, 200, 22), (YELLOW, 135, 22), (BLUE, 70, 22))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"ruffle_{i}", r * 2, h), *mat), z=24 + i * 10))

    return s3d.assembly("pet_dog_snuffle_mat_flower", *parts)
