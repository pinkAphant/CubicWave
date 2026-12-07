"""Elevated wooden-pallet floor scavenger tarp tent (2400x2600x1920mm)."""
import sand3d as s3d

TARP = ("fabric", "#7A6A52")
FRAME = ("painted_metal", "#6E5438")
WOOD = ("pine", "#7E6242")
STEEL = ("steel", "#34383E")
LAMP = ("light", "#FFD878")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("ground_mat", 2400, 2600, 48), *WOOD), z=0))
    parts.append(s3d.at(s3d.material(s3d.wedge("tarp_body", 2400, 2600, 1872, top=120), *TARP), z=48))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("ridge_post_f", 54, 1920), *STEEL), y=-1240, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ridge_post_b", 54, 1920), *STEEL), y=1240, z=0))
    return s3d.assembly("wasteland_tent_pallet_elevated", *parts)
