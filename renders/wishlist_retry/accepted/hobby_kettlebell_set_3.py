"""Trio of cast-iron competition kettlebells (8, 16, 24 kg) on rubber mat."""
import sand3d as s3d

MAT = ("rubber", "#23262C")
PINK = ("painted_metal", "#FF5983")
YELLOW = ("painted_metal", "#FFCA3A")
GREEN = ("painted_metal", "#24A848")


def build():
    parts = [s3d.at(s3d.material(s3d.box("rubber_mat", 580, 240, 12), *MAT), z=0)]
    with s3d.facets(8):
        for i, (d, mat) in enumerate(((140, PINK), (180, YELLOW), (220, GREEN))):
            x = -190 + i * 190
            parts.append(s3d.at(s3d.material(s3d.sphere(f"bell_{i}", d), *mat), x=x, z=12))
            parts.append(s3d.at(s3d.material(s3d.torus(f"handle_{i}", d * 0.72, 18), *mat), x=x, z=12 + d - 10, rx=90))
    return s3d.assembly("hobby_kettlebell_set_3", *parts)
