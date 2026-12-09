"""Layered `brass` (#c9a24b) lotus-flower incense cone & stick dish seated at z=0 with six upturned petal leaves and center hole."""
import sand3d as s3d

BRASS = ("brass", "#c9a24b")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("lotus_base", 44, 10), *BRASS), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("lotus_core", 34, 22, d2=14), *BRASS), z=10))
    for i in range(6):
        parts.append(s3d.at(s3d.material(s3d.box(f"lotus_petal_{i}", 22, 10, 10), *BRASS), x=0, y=32, z=10, rz=i * 60))
    return s3d.assembly("incense_lotus_brass", *parts)
