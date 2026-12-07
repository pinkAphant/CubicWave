"""Chunky gingerbread cookie figurine on wooden stand with icing buttons (150x60x220 mm)."""
import sand3d as s3d

GINGER = ("oak", "#A66230")
ICING = ("snow", "#F8F6F0")
RED = ("glossy_plastic", "#D42424")
GREEN = ("glossy_plastic", "#217A38")
WALNUT = ("walnut", "#4E301B")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("cookie_stand", 120, 60, 18), *WALNUT), 3),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("leg_l", 34, 24, 64), *GINGER), 6), x=-24, z=18),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("leg_r", 34, 24, 64), *GINGER), 6), x=24, z=18),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("torso", 76, 26, 76), *GINGER), 8), z=76),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("arms", 146, 22, 28), *GINGER), 6), z=118),
    ]
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.sphere("cookie_head", 64), *GINGER), z=152))
        for i, bz in enumerate((92, 118)):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"btn_{i}", 14), *(RED if i == 0 else GREEN)), y=-14, z=bz))
        parts.append(s3d.at(s3d.material(s3d.sphere("eye_l", 10), *ICING), x=-12, y=-28, z=184))
        parts.append(s3d.at(s3d.material(s3d.sphere("eye_r", 10), *ICING), x=12, y=-28, z=184))
    return s3d.assembly("xmas_gingerbread_man_standee", *parts)
