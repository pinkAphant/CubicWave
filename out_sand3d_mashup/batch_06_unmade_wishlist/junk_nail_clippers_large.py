"""Heavy-duty wide-jaw toenail clipper with textured rubber grip (105x22x26 mm)."""
import sand3d as s3d

STEEL = ("steel", "#98A0A8")
GRIP = ("rubber", "#242830")


def build():
    parts = [
        s3d.material(s3d.box("heavy_jaw_bot", 94, 20, 5), *STEEL),
        s3d.at(s3d.material(s3d.box("heavy_jaw_top", 94, 20, 5), *STEEL), z=12, ry=6),
        s3d.at(s3d.material(s3d.box("heavy_lever", 88, 16, 4), *STEEL), x=6, z=20, ry=-8),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("grip_sleeve", 56, 22, 8), *GRIP), 2), x=14, z=18, ry=-8),
    ]
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("heavy_pin", 6, 22), *STEEL), x=-34, z=0))
    return s3d.assembly("junk_nail_clippers_large", *parts)
