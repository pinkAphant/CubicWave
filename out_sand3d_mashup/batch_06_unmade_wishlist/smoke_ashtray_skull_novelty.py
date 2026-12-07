"""Stylized geometric ceramic skull ashtray with recessed crown bowl (125x145x70 mm)."""
import sand3d as s3d

BONE = ("ceramic", "#EDE8DC")
DARK = ("ceramic", "#22252A")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("skull_jaw", 76, 62, 26), *BONE), 6),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("skull_cranium", 114, 128, 48), *BONE), 14), y=12, z=20),
        s3d.at(s3d.material(s3d.box("skull_bowl_recess", 76, 76, 8), *DARK), y=14, z=62),
    ]
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("eye_sock_l", 22), *DARK), x=-24, y=-46, z=36))
        parts.append(s3d.at(s3d.material(s3d.sphere("eye_sock_r", 22), *DARK), x=24, y=-46, z=36))
    return s3d.assembly("smoke_ashtray_skull_novelty", *parts)
