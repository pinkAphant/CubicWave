"""Trio of cast-iron competition kettlebells (8, 16, 24 kg) on rubber mat."""
import sand3d as s3d

RUBBER = ("rubber", "#23262C")
PINK = ("painted_metal", "#FF5983")
YELLOW = ("painted_metal", "#FFCA3A")
GREEN = ("painted_metal", "#24A848")


def _kettlebell(prefix, mat, cx, dia, h_body, h_handle):
    with s3d.facets(8):
        body = s3d.at(s3d.material(s3d.sphere(f"{prefix}_body", dia), *mat), x=cx, z=h_body // 2)
        handle = s3d.at(s3d.material(s3d.torus(f"{prefix}_handle", dia // 2, 22), *mat), x=cx, z=h_body + h_handle // 2 - 10, rx=90)
    return [body, handle]


def build():
    parts = [s3d.material(s3d.box("rubber_mat", 580, 240, 16), *RUBBER)]
    parts += _kettlebell("kb_8", PINK, -180, 140, 120, 110)
    parts += _kettlebell("kb_16", YELLOW, 0, 180, 150, 120)
    parts += _kettlebell("kb_24", GREEN, 190, 220, 180, 130)
    return s3d.assembly("hobby_kettlebell_set_3", *parts)
