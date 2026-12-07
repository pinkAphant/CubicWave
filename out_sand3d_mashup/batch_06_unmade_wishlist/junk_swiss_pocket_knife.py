"""Red-scaled multi-tool pocket knife with fanned blade and corkscrew (115x48x22 mm)."""
import sand3d as s3d

RED = ("glossy_plastic", "#C92424")
STEEL = ("chrome", "#D8DEE6")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("knife_scale", 92, 22, 18), *RED), 4),
        s3d.at(s3d.material(s3d.box("main_blade", 68, 12, 3), *STEEL), x=-52, y=-16, z=8, rz=24),
        s3d.at(s3d.material(s3d.box("can_opener", 36, 10, 3), *STEEL), x=48, y=-12, z=8, rz=-32),
        s3d.at(s3d.material(s3d.box("corkscrew", 32, 6, 6), *STEEL), y=22, z=8, rz=75),
    ]
    return s3d.assembly("junk_swiss_pocket_knife", *parts)
