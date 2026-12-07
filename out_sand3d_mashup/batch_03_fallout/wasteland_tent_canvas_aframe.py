"""Classic olive-canvas wasteland scavenger A-frame tent (2200x2800x1780mm)."""
import sand3d as s3d

TARP = ("fabric", "#5D6648")
FRAME = ("painted_metal", "#3D352B")
WOOD = ("pine", "#7E6242")
STEEL = ("steel", "#34383E")
LAMP = ("light", "#FFD878")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("ground_mat", 2200, 2800, 48), *WOOD), z=0))
    parts.append(s3d.at(s3d.material(s3d.wedge("tarp_body", 2200, 2800, 1732, top=120), *TARP), z=48))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("ridge_post_f", 54, 1780), *STEEL), y=-1340, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ridge_post_b", 54, 1780), *STEEL), y=1340, z=0))
    return s3d.assembly("wasteland_tent_canvas_aframe", *parts)
