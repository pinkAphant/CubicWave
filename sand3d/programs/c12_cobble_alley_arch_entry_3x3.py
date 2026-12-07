"""Faceted old-town masonry portal over an open cobbled alley."""
import sand3d as s3d
from c12_rambler_common import box

ROAD = ("rock", "#63605b")
PIER = ("rock", "#848078")
ARCH = ("rock", "#8e8a82")
COPING = ("ceramic", "#9b4d3c")
PIECE_META = {"colliderMode": "trimesh"}


def build():
    parts = [box("cobble_roadway", 3000, 3000, 120, ROAD),
             box("left_masonry_pier", 350, 1000, 2100, PIER, x=-1325, z=120),
             box("right_masonry_pier", 350, 1000, 2100, PIER, x=1325, z=120),
             box("arch_keystone", 600, 1000, 400, ARCH, z=2650),
             box("terracotta_coping", 3000, 1000, 150, COPING, z=3050)]
    for sign in (-1, 1):
        parts.append(box("arch_middle_voussoir", 550, 1000, 400, ARCH, x=sign * 575, z=2450))
        parts.append(box("arch_spring_voussoir", 350, 1000, 450, ARCH, x=sign * 1000, z=2100))
    for y in range(-1350, 1500, 300):
        parts.append(box("cobble_course_joint", 2300, 20, 10, PIER, y=y, z=120))
    return s3d.assembly("c12_cobble_alley_arch_entry_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_cobble_alley_arch_entry_3x3.glb")
