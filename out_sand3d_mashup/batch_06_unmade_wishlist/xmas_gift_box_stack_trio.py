"""Stacked trio of three wrapped Christmas presents with bows (300x300x410 mm)."""
import sand3d as s3d

RED = ("glossy_plastic", "#C92424")
BLUE = ("glossy_plastic", "#2357A8")
GOLD = ("brass", "#E2B944")
WHITE = ("fabric", "#F2F2EE")
GREEN = ("fabric", "#1F7A3E")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("gift_bot", 280, 280, 150), *RED), 4),
        s3d.material(s3d.box("gift_bot_rib_x", 284, 30, 152), *GOLD),
        s3d.material(s3d.box("gift_bot_rib_y", 30, 284, 152), *GOLD),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("gift_mid", 200, 200, 130), *BLUE), 4), z=150, rz=18),
        s3d.at(s3d.material(s3d.box("gift_mid_rib_x", 204, 24, 132), *WHITE), z=150, rz=18),
        s3d.at(s3d.material(s3d.box("gift_mid_rib_y", 24, 204, 132), *WHITE), z=150, rz=18),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("gift_top", 130, 130, 100), *GOLD), 3), z=280, rz=-12),
        s3d.at(s3d.material(s3d.box("gift_top_rib_x", 134, 20, 102), *GREEN), z=280, rz=-12),
        s3d.at(s3d.material(s3d.box("gift_top_rib_y", 20, 134, 102), *GREEN), z=280, rz=-12),
    ]
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("top_bow_knot", 24), *GREEN), z=380))
        parts.append(s3d.at(s3d.material(s3d.torus("top_bow_a", 52, 12), *GREEN), z=386, rx=20))
        parts.append(s3d.at(s3d.material(s3d.torus("top_bow_b", 52, 12), *GREEN), z=386, ry=20))
    return s3d.assembly("xmas_gift_box_stack_trio", *parts)
