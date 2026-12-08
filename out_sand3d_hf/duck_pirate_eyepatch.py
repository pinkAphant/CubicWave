"""Pirate rubber duck with tricorn, bright emblem, and diagonal eye patch."""
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 94, 110, 114
YELLOW = ("rubber", "#F5D028")
ORANGE = ("rubber", "#F07822")
BLACK = ("plastic", "#26282C")
SILVER = ("painted_metal", "#E8ECEF")


def build():
    parts = []
    with s3d.facets(16):
        body = s3d.loft("plump_oval_body", s3d.at(s3d.ellipse(70, 78), y=8, z=0), s3d.at(s3d.ellipse(92, 94), y=8, z=58))
        head = s3d.loft("round_head", s3d.at(s3d.circle(38), y=-18, z=42), s3d.at(s3d.circle(56), y=-18, z=96))
    parts += [s3d.material(body, *YELLOW), s3d.material(head, *YELLOW)]
    parts.append(s3d.at(s3d.material(s3d.wedge("upturned_tail", 28, 22, 30, top=8), *YELLOW), y=44, z=38, rz=180))
    parts.append(s3d.at(s3d.material(s3d.box("flat_bill", 36, 24, 10), *ORANGE), y=-43, z=65))
    for side in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box("wing", 10, 42, 24), *YELLOW), x=side * 39, y=10, z=25, ry=side * -18))
    brim_profile = s3d.poly([(-47, -22), (-24, -34), (0, -25), (24, -34), (47, -22), (28, 24), (0, 34), (-28, 24)])
    parts.append(s3d.at(s3d.material(s3d.extrude("black_tricorn_brim", brim_profile, 10), *BLACK), y=-12, z=88))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("tricorn_crown", 54, 16, d2=34), *BLACK), y=-10, z=98))
    parts.append(s3d.at(s3d.material(s3d.box("silver_hat_emblem", 12, 10, 12), *SILVER), y=-37, z=96))
    parts.append(s3d.at(s3d.material(s3d.box("diagonal_eyepatch_strap", 50, 10, 10), *BLACK), y=-43, z=76, ry=-18))
    parts.append(s3d.at(s3d.material(s3d.box("black_eyepatch", 18, 10, 18), *BLACK), x=-16, y=-47, z=68))
    parts.append(s3d.at(s3d.material(s3d.box("visible_eye", 10, 10, 10), *BLACK), x=17, y=-39, z=78))
    return s3d.assembly("duck_pirate_eyepatch", *parts)
