"""Wrapped square Christmas gift box with satin cross ribbons and 4-loop bow (260x260x240 mm)."""
import sand3d as s3d

WRAP = ("glossy_plastic", "#C92424")
LID = ("glossy_plastic", "#B01E1E")
RIBBON = ("brass", "#E8C148")


def build():
    parts = []
    box_body = s3d.chamfer(s3d.material(s3d.box("gift_body", 250, 250, 180), *WRAP), 4)
    lid = s3d.at(s3d.chamfer(s3d.material(s3d.box("gift_lid", 264, 264, 42), *LID), 4), z=160)
    rib_x = s3d.at(s3d.material(s3d.box("ribbon_x", 268, 36, 206), *RIBBON), z=0)
    rib_y = s3d.at(s3d.material(s3d.box("ribbon_y", 36, 268, 206), *RIBBON), z=0)
    parts.extend([box_body, lid, rib_x, rib_y])
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.sphere("bow_knot", 32), *RIBBON), z=200))
        for idx, rz in enumerate((0, 90, 180, 270)):
            loop = s3d.at(s3d.material(s3d.torus(f"bow_loop_{idx}", 68, 16), *RIBBON), x=32 if rz == 0 else (-32 if rz == 180 else 0), y=32 if rz == 90 else (-32 if rz == 270 else 0), z=206, rx=22 if rz in (0, 180) else 0, ry=22 if rz in (90, 270) else 0, rz=rz)
            parts.append(loop)
    return s3d.assembly("xmas_gift_box_square_bow", *parts)
