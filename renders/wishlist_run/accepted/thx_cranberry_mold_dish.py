"""Cut-glass cranberry serving boat with ribbed jelly log and knife."""
import sand3d as s3d

GLASS = ("glass", "#e6f4f8")
CRANBERRY = ("glass", "#991b1b")
STEEL = ("brushed_steel", "#c5ccd2")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("scalloped_serving_boat", 195, 12), *GLASS), z=0))
        parts.append(s3d.at(s3d.material(s3d.tube("boat_rim", 195, 175, 28), *GLASS), z=12))
        parts.append(s3d.at(s3d.material(s3d.cylinder("jelly_log", 76, 155), *CRANBERRY), x=-48, y=0, z=12, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("knife_blade", 24, 110), *STEEL), x=42, y=-25, z=12, ry=90))
        parts.append(s3d.at(s3d.material(s3d.box("knife_handle", 65, 22, 12), *STEEL), x=115, y=-25, z=12))
    return s3d.assembly("thx_cranberry_mold_dish", *parts)
