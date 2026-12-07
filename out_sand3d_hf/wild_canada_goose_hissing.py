"""Territorial urban park Canada goose lunging forward with lowered hissing neck at z=0."""
import sand3d as s3d

RUBBER = ("rubber", "#22252A")
BODY_GREY = ("leather", "#7A6A58")
WHITE = ("fabric", "#F2F0EA")
BLACK = ("velvet", "#1B1D21")


def build():
    parts = []
    # Dark rubber webbed feet planted wide at z=0 + legs
    for side, sx in (("left", -74), ("right", 74)):
        parts.append(s3d.at(s3d.material(s3d.box(f"web_foot_{side}", 90, 130, 18), *RUBBER), x=sx, y=10, z=0))
        with s3d.facets(6):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"leg_{side}", 24, 180), *RUBBER), x=sx, y=0, z=16))

    # Bulky grey-brown torso (y=-275..+140, z=170..320)
    parts.append(s3d.at(s3d.material(s3d.box("goose_torso", 210, 415, 150), *BODY_GREY), y=-68, z=170))

    # Long glossy-black velvet S-curved neck thrust aggressively forward (max Z = 620)
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.cylinder("neck_lower", 80, 180), *BLACK), y=130, z=260, rx=-38))
        parts.append(s3d.at(s3d.material(s3d.cylinder("neck_upper", 62, 180), *BLACK), y=260, z=390, rx=-34))

    # White rump patch protruding past rear of torso (y=-290..-200 -> total Y = 760 mm)
    parts.append(s3d.at(s3d.material(s3d.box("white_rump", 110, 90, 70), *WHITE), y=-245, z=230))
    parts.append(s3d.at(s3d.material(s3d.box("wing_left", 44, 250, 110), *BODY_GREY), x=-118, y=-40, z=230))
    parts.append(s3d.at(s3d.material(s3d.box("wing_right", 44, 250, 110), *BODY_GREY), x=118, y=-40, z=230))

    # Head, white chinstrap band, and open flat black bill (y=-255..+505 = 760 mm)
    parts.append(s3d.at(s3d.material(s3d.box("goose_head", 64, 80, 64), *BLACK), y=370, z=556))
    parts.append(s3d.at(s3d.material(s3d.box("chinstrap", 68, 34, 24), *WHITE), y=364, z=548))
    parts.append(s3d.at(s3d.material(s3d.box("upper_bill", 38, 76, 16), *RUBBER), y=432, z=576))
    parts.append(s3d.at(s3d.material(s3d.box("lower_bill", 34, 68, 12), *RUBBER), y=428, z=552, rx=-12))

    return s3d.assembly("wild_canada_goose_hissing", *parts)
