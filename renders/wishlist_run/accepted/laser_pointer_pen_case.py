"""Brushed aluminium presentation laser-pointer pen in an open velvet gift box."""
import sand3d as s3d

ALU = ("aluminium", "#B8C0C8")
VELVET = ("velvet", "#26282E")
RED = ("light", "#FF3B30")


def build():
    with s3d.facets(16):
        # Open velvet-lined gift box (158 x 42 x 22 mm)
        box_outer = s3d.at(
            s3d.material(s3d.box("gift_box_outer", 158, 42, 22), *VELVET),
            x=0,
            y=0,
            z=0,
        )
        box_cavity = s3d.at(
            s3d.box("gift_box_cavity", 146, 30, 16),
            x=0,
            y=0,
            z=8,
        )
        gift_box = s3d.cut(box_outer, box_cavity)

        # Brushed aluminium laser-pointer pen resting inside the box
        pen_body = s3d.at(
            s3d.material(s3d.cylinder("pen_aluminium_body", 14, 128), *ALU),
            x=-68,
            y=0,
            z=15,
            ry=90,
        )
        pen_nose = s3d.at(
            s3d.material(s3d.cone("pen_nose_cone", 14, 18, d2=4), *ALU),
            x=60,
            y=0,
            z=15,
            ry=90,
        )
        pen_laser = s3d.at(
            s3d.material(s3d.cylinder("pen_laser_tip", 4, 6), *RED),
            x=78,
            y=0,
            z=15,
            ry=90,
        )
        pen_clip = s3d.at(
            s3d.material(s3d.box("pen_pocket_clip", 36, 4, 4), *ALU),
            x=-48,
            y=0,
            z=20,
        )

    return s3d.assembly("laser_pointer_pen_case", gift_box, pen_body, pen_nose, pen_laser, pen_clip)
