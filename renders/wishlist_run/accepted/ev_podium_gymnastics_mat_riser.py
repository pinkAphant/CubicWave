"""Stylized low-poly gymnastics mat riser podium seated at z=0 (2200x1600x420 mm)."""
import sand3d as s3d

FABRIC = ("fabric", "#285898")
PINE = ("pine", "#C4965A")
RUBBER = ("rubber", "#22262C")


def build():
    parts = []
    # Pine competition springboard base (2200 x 1600 x 120)
    base = s3d.at(s3d.material(s3d.box("pine_springboard_base", 2200, 1600, 120), *PINE), z=0)
    parts.append(base)

    # Thick beveled fabric landing mat block (2120 x 1520 x 300 at z=120..420)
    mat = s3d.at(s3d.material(s3d.box("fabric_landing_mat", 2120, 1520, 300), *FABRIC), z=120)
    parts.append(mat)

    # Front rubber grip strip on mat front edge
    grip = s3d.at(s3d.material(s3d.box("front_grip_strip", 2080, 40, 24), *RUBBER), y=-740, z=396)
    parts.append(grip)

    return s3d.assembly("ev_podium_gymnastics_mat_riser", *parts)
