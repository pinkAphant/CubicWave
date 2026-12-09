"""Eaves rail hung with 7 teru-teru-bozu weather dolls seated at z=0."""
import sand3d as s3d

PINE = ("pine", "#B88F58")
FABRIC = ("fabric", "#F4F4F0")
RED = ("painted_metal", "#C9342C")

WIDTH = 920
DEPTH = 220
HEIGHT = 680


def build():
    parts = []
    # Twin vertical pine posts at x=+-440 (spanning 920 mm)
    for side, sx in [("left", -1), ("right", 1)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"post_{side}", 40, 40, HEIGHT), *PINE), x=sx * 440, z=0))

    # Top crossbar at z=640..680
    parts.append(s3d.at(s3d.material(s3d.box("top_crossbar", 840, 36, 40), *PINE), z=640))

    # 7 teru-teru-bozu dolls suspended from top_crossbar
    with s3d.facets(6):
        for i in range(7):
            dx = -360 + i * 120
            parts.append(s3d.at(s3d.material(s3d.box(f"cord_{i}", 10, 10, 120), *PINE), x=dx, z=520))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"ghost_{i}", 76), *FABRIC), x=dx, z=444))
            parts.append(s3d.at(s3d.material(s3d.box(f"beak_{i}", 16, 16, 16), *RED), x=dx, y=-38, z=474))

    return s3d.assembly("wf_jp_teru_teru_bozu_rack", *parts)
