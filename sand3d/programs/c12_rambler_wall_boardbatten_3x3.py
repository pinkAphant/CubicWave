"""Board-and-batten rambler accent wall with walnut drip ledge."""
import sand3d as s3d
from c12_rambler_common import box

PINE = ("pine", "#3b4046")
WALNUT = ("walnut", "#6e4a2f")
CERAMIC = ("ceramic", "#efece4")
PIECE_META = {"colliderMode": "trimesh"}


def build():
    parts = [box("batten_wall_core", 3000, 180, 3000, PINE, y=0),
             box("interior_drywall", 3000, 20, 3000, CERAMIC, y=100),
             box("walnut_drip_ledge", 3000, 30, 60, WALNUT, y=-91, z=170)]
    for i in range(10):
        parts.append(box(f"vertical_batten_{i}", 40, 20, 3000, PINE,
                         x=-1350 + i * 300, y=-100))
    return s3d.assembly("c12_rambler_wall_boardbatten_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_rambler_wall_boardbatten_3x3.glb")
