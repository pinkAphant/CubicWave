"""Textured silicone pet slow-feeder lick mat with raised maze ridges."""
import sand3d as s3d

MAT = ("rubber", "#42B89C")
BUMP = ("rubber", "#2E8B74")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.box("lick_mat_base", 240, 240, 10), *MAT), z=0))
        for i, (bx, by) in enumerate(((-60, -60), (0, -60), (60, -60), (-60, 0), (60, 0), (-60, 60), (0, 60), (60, 60))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"maze_bump_{i}", 36, 14), *BUMP), x=bx, y=by, z=10))
    return s3d.assembly("pet_cat_lick_mat_suction_tray", *parts)
