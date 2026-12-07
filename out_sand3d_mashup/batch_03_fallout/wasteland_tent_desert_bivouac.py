"""Mojave desert-tan khaki two-person bivouac tent (2100x2500x1620mm)."""
import sand3d as s3d

TARP = ("fabric", "#A8946E")
FRAME = ("painted_metal", "#5A4E3C")
WOOD = ("pine", "#7E6242")
STEEL = ("steel", "#34383E")
LAMP = ("light", "#FFD878")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("ground_mat", 2100, 2500, 48), *WOOD), z=0))
    parts.append(s3d.at(s3d.material(s3d.wedge("tarp_body", 2100, 2500, 1572, top=120), *TARP), z=48))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("ridge_post_f", 54, 1620), *STEEL), y=-1190, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ridge_post_b", 54, 1620), *STEEL), y=1190, z=0))
    return s3d.assembly("wasteland_tent_desert_bivouac", *parts)
