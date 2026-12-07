"""Domed crystal paperweight with suspended colorful glass swirl core (85x85x68 mm)."""
import sand3d as s3d

GLASS = ("glass", "#EBF7FA")
SWIRL_A = ("glossy_plastic", "#2A68C8")
SWIRL_B = ("glossy_plastic", "#FF5983")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("pw_base", 68, 12), *GLASS))
        parts.append(s3d.at(s3d.material(s3d.sphere("pw_dome", 84), *GLASS), z=0))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.torus("swirl_1", 34, 10), *SWIRL_A), z=26, rx=32))
        parts.append(s3d.at(s3d.material(s3d.torus("swirl_2", 26, 8), *SWIRL_B), z=30, ry=-32))
    return s3d.assembly("junk_paperweight_glass_swirl", *parts)
