"""Eaves rail hung with 7 teru-teru-bozu weather dolls."""
import sand3d as s3d

PINE = ("pine", "#B88F58")
FABRIC = ("fabric", "#F4F4F0")
RED = ("fabric", "#C9342C")


def build():
    parts = []
    # Crossbar at z=640..680 (920 mm wide)
    parts.append(s3d.at(s3d.material(s3d.box("eaves_crossbar", 920, 56, 40), *PINE), z=640))
    # 7 hanging teru-teru-bozu dolls
    with s3d.facets(6):
        for i in range(7):
            dx = -360 + i * 120
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cord_{i}", 12, 220), *PINE), x=dx, z=420))
            parts.append(s3d.at(s3d.material(s3d.cone(f"ghost_{i}", 96, 220), *FABRIC), x=dx, z=200))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"collar_{i}", 36), *RED), x=dx, z=400))

    return s3d.assembly("wf_jp_teru_teru_bozu_rack", *parts)
