"""L-shaped outside-corner rambler wall bay with mitered birch corner trim."""
import sand3d as s3d
from c12_rambler_common import box

PINE = ("pine", "#95a193")
BIRCH = ("birch", "#f2efe8")
CONCRETE = ("concrete", "#868885")
DRYWALL = ("ceramic", "#efece4")
PIECE_META = {"colliderMode": "trimesh"}


def build():
    parts = [
        box("plinth_arm_x", 2996, 236, 500, CONCRETE, x=2, y=-1378, z=0),
        box("plinth_arm_y", 236, 2860, 500, CONCRETE, x=-1378, y=70, z=0),
        box("corner_trim_face_y", 140, 34, 3000, BIRCH, x=-1430, y=-1483, z=0),
        box("corner_trim_face_x", 34, 196, 3000, BIRCH, x=-1483, y=-1368, z=0),
        box("core_arm_x", 2996, 176, 2500, PINE, x=2, y=-1388, z=500),
        box("drywall_arm_x", 2996, 20, 2500, DRYWALL, x=2, y=-1290, z=500),
        box("core_arm_y", 176, 2790, 2500, PINE, x=-1388, y=105, z=500),
        box("drywall_arm_y", 20, 2790, 2500, DRYWALL, x=-1290, y=105, z=500),
    ]
    for i in range(10):
        h = 250 if i == 9 else 246
        z = 500 + i * 250
        parts.append(box(f"lap_course_x_{i}", 2996, 20, h, PINE, x=2, y=-1486, z=z))
        parts.append(box(f"lap_course_y_{i}", 20, 2790, h, PINE, x=-1486, y=105, z=z))
    return s3d.assembly("c12_rambler_wall_corner_trim_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_rambler_wall_corner_trim_3x3.glb")
