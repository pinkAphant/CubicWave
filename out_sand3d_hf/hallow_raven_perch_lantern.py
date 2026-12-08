"""Gothic brass lantern with open amber panes and a perched raven."""
import sand3d as s3d

STEEL = ("steel", "#1e2226")
BRASS = ("brass", "#8c6d32")
AMBER = ("light", "#f59e0b")
RAVEN = ("plastic", "#141619")
BONE = ("ceramic", "#d6d3c8")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.box("skull_base", 180, 210, 28), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_brass_step", 146, 18), *BRASS), z=28))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_post", 34, 72), *STEEL), z=46))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_lower_tray", 150, 18), *BRASS), z=118))
        for x in (-50, 50):
            for y in (-50, 50):
                parts.append(s3d.at(s3d.material(s3d.box(f"corner_mullion_{x}_{y}", 14, 14, 132), *BRASS), x=x, y=y, z=136))
        parts.append(s3d.at(s3d.material(s3d.box("lantern_top_frame", 150, 150, 16), *BRASS), z=250))
        parts.append(s3d.at(s3d.material(s3d.cone("amber_flame", 48, 102), *AMBER), z=136))
        parts.append(s3d.at(s3d.material(s3d.cone("hipped_lantern_roof", 184, 48, d2=54), *BRASS), z=266))
        parts.append(s3d.at(s3d.material(s3d.cylinder("roof_perch", 34, 20), *STEEL), z=314))
        parts.append(s3d.at(s3d.material(s3d.sphere("raven_body", 70), *RAVEN), x=0, y=4, z=285))
        parts.append(s3d.at(s3d.material(s3d.sphere("raven_head", 44), *RAVEN), x=-21, y=-5, z=316))
        parts.append(s3d.at(s3d.material(s3d.cone("raven_beak", 24, 34), *BRASS), x=-42, y=-5, z=331, ry=-90))
        parts.append(s3d.at(s3d.material(s3d.cone("raven_tail", 34, 52, d2=10), *RAVEN), x=28, y=16, z=289, ry=42))
        for sx, tag in ((-1, "left"), (1, "right")):
            parts.append(s3d.at(s3d.material(s3d.cone(f"folded_wing_{tag}", 38, 66, d2=10), *RAVEN),
                                x=sx * 22, y=8, z=285))
    skull = s3d.at(s3d.material(s3d.box("skull_face", 46, 12, 30), *BONE), y=-88, z=5)
    parts.append(skull)
    return s3d.assembly("hallow_raven_perch_lantern", *parts)
