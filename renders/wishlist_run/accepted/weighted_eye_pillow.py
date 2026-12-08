"""weighted_eye_pillow — 210x96x28 mm silk-covered velvet weighted eye pillow.

Rectangular `velvet` (#486888) pillow with a stitched end seam and a flaxseed
weight bulge along the lower edge.
"""
import sand3d as s3d

VELVET = ("velvet", "#486888")
SEAM = ("fabric", "#3A5670")


def build():
    body = s3d.chamfer(s3d.material(s3d.box("pillow_body", 210, 96, 24), *VELVET), 10)
    body = s3d.at(body, z=4)
    seam = s3d.at(s3d.material(s3d.box("end_seam", 12, 96, 10), *SEAM), x=99, z=14)
    bulge = s3d.at(s3d.material(s3d.box("flaxseed_bulge", 190, 20, 10), *VELVET), y=-30, z=0)
    return s3d.assembly("weighted_eye_pillow", body, seam, bulge)
