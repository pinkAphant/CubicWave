"""Standing yellow-and-red superglue squeeze tube with needle nozzle."""
import sand3d as s3d

YELLOW = ("painted_metal", "#E8C428")
RED = ("painted_metal", "#C92A2E")
DARK = ("plastic", "#26282C")
WHITE = ("plastic", "#F2F2EC")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("crimped_base", 18, 10), *YELLOW), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tube_shoulder", 24, 56), *YELLOW), z=10))
        parts.append(s3d.at(s3d.material(s3d.cylinder("label_band", 26, 24), *RED), z=26))
        parts.append(s3d.at(s3d.material(s3d.cone("tube_neck", 16, 16, d2=10), *YELLOW), z=66))
        parts.append(s3d.at(s3d.material(s3d.cone("needle_nozzle", 10, 14, d2=2), *WHITE), z=82))
        parts.append(s3d.at(s3d.material(s3d.cone("pointed_cap", 18, 12, d2=4), *DARK), z=96))
    return s3d.assembly("superglue_tube_cap", *parts)
