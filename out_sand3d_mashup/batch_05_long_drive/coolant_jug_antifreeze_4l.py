"""Classic 4L yellow HDPE radiator antifreeze jug with pass-through handle (195x115x315 mm)."""
import sand3d as s3d

JUG_YEL = ("plastic", "#D9AE2B")
CAP_BLK = ("plastic", "#222428")
LABEL = ("plastic", "#2E7A44")


def build():
    parts = []
    body = s3d.chamfer(s3d.material(s3d.box("jug_body", 195, 115, 275), *JUG_YEL), 12)
    handle_hole = s3d.at(s3d.box("handle_cut", 42, 140, 115), x=-58, z=135)
    parts.append(s3d.cut(body, handle_hole))
    # Front label panel
    parts.append(s3d.at(s3d.material(s3d.box("label", 115, 6, 155), *LABEL), x=22, y=-58, z=65))
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("neck", 38, 26), *JUG_YEL), x=58, z=272))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cap", 44, 22), *CAP_BLK), x=58, z=294))
    asm = s3d.assembly("coolant_jug_antifreeze_4l", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
