"""Rambler facade wall with terracotta masonry wainscot and water-table sill."""
import sand3d as s3d
from c12_rambler_common import box, profile

CORE = ("pine", "#ebe3d2")
TERRA = ("ceramic", "#9a4938")
SILL = ("concrete", "#b8b4aa")
PIECE_META = {"colliderMode": "trimesh"}

SILL_SECTION = [(-120, 1100), (30, 1100), (30, 1180), (-120, 1130)]


def build():
    parts = [box("facade_core", 3000, 220, 3000, CORE, y=10),
             profile("water_table_sill", SILL_SECTION, 3000, SILL)]
    for i in range(5):
        parts.append(box(f"masonry_course_{i}", 3000, 24, 216, TERRA,
                         y=-108, z=i * 220))
    for i in range(7):
        h = 260 if i == 6 else 256
        parts.append(box(f"lap_course_{i}", 3000, 24, h, CORE,
                         y=-98, z=1180 + i * 260))
    return s3d.assembly("c12_rambler_wall_masonry_base_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_rambler_wall_masonry_base_3x3.glb")
