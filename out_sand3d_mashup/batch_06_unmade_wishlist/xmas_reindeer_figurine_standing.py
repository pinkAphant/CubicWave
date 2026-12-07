"""Stylized geometric standing reindeer figurine with branching antlers and red nose (220x100x320 mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#6E4427")
GOLD = ("brass", "#D9AC3C")
NOSE = ("light", "#FF2E2E")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("deer_plinth", 210, 96, 20), *WALNUT), 3),
        s3d.at(s3d.material(s3d.box("leg_fl", 18, 18, 95), *WALNUT), x=-52, y=-22, z=20),
        s3d.at(s3d.material(s3d.box("leg_fr", 18, 18, 95), *WALNUT), x=-52, y=22, z=20),
        s3d.at(s3d.material(s3d.box("leg_bl", 18, 18, 95), *WALNUT), x=52, y=-22, z=20),
        s3d.at(s3d.material(s3d.box("leg_br", 18, 18, 95), *WALNUT), x=52, y=22, z=20),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("torso", 140, 58, 56), *WALNUT), 10), z=110),
        s3d.at(s3d.material(s3d.box("neck", 32, 34, 78), *WALNUT), x=-48, z=156, ry=-20),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("head", 58, 36, 34), *WALNUT), 8), x=-64, z=220),
        s3d.at(s3d.material(s3d.box("antler_l", 10, 10, 76), *GOLD), x=-48, y=-16, z=246, rx=20),
        s3d.at(s3d.material(s3d.box("antler_r", 10, 10, 76), *GOLD), x=-48, y=16, z=246, rx=-20),
    ]
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("rudolph_nose", 18), *NOSE), x=-94, z=228))
    return s3d.assembly("xmas_reindeer_figurine_standing", *parts)
