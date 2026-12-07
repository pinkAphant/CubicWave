"""Egg-shaped spherical lip balm pod with twist seam and flat base (44x44x44 mm)."""
import sand3d as s3d

POD = ("plastic", "#F28AB2")
SEAM = ("plastic", "#E06A98")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.cylinder("pod_foot", 28, 6), *POD))
        parts.append(s3d.at(s3d.material(s3d.sphere("pod_sphere", 44), *POD), z=2))
        parts.append(s3d.at(s3d.material(s3d.torus("pod_seam", 44, 3), *SEAM), z=22))
    return s3d.assembly("junk_lip_balm_sphere_pod", *parts)
