"""Contemporary rambler lap-siding wall with foundation skirt and frieze."""
import sand3d as s3d
from c12_rambler_common import box

PINE = ("pine", "#95a193")
BIRCH = ("birch", "#f2efe8")
CONCRETE = ("concrete", "#868885")
CERAMIC = ("ceramic", "#efece4")
PIECE_META = {"colliderMode": "trimesh"}


def build():
    parts = [box("siding_wall_core", 3000, 180, 3000, PINE),
             box("interior_drywall", 3000, 16, 3000, CERAMIC, y=98),
             box("interior_baseboard", 3000, 20, 120, BIRCH, y=100, z=0),
             box("foundation_skirt", 3000, 50, 500, CONCRETE, y=-85, z=0),
             box("top_frieze", 3000, 30, 200, BIRCH, y=-95, z=2800)]
    for i in range(10):
        parts.append(box(f"lap_course_{i}", 3000, 20, 226, PINE,
                         y=-96, z=500 + i * 230))
    return s3d.assembly("c12_rambler_wall_siding_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_rambler_wall_siding_3x3.glb")
