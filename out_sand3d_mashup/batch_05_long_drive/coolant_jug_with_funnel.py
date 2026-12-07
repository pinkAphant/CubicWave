"""Green 5L radiator coolant jug with an orange plastic funnel jammed into the open neck (210x125x425 mm)."""
import sand3d as s3d

GREEN_JUG = ("plastic", "#368C4E")
ORANGE = ("plastic", "#D96624")


def build():
    parts = []
    body = s3d.chamfer(s3d.material(s3d.box("jug", 210, 125, 275), *GREEN_JUG), 12)
    hole = s3d.at(s3d.box("h_cut", 42, 150, 110), x=-62, z=135)
    parts.append(s3d.cut(body, hole))
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("neck", 40, 26), *GREEN_JUG), x=58, z=272))
        parts.append(s3d.at(s3d.material(s3d.cylinder("funnel_stem", 24, 58), *ORANGE), x=58, z=290))
        parts.append(s3d.at(s3d.material(s3d.cone("funnel_bowl", 118, 92, d2=26), *ORANGE), x=58, z=424, rx=180))
    asm = s3d.assembly("coolant_jug_with_funnel", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
