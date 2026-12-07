"""Tall workshop tool cupboard with upper blueprint scroll cubby 840x560x1920 mm."""
import sand3d as s3d

WOOD = ("oak", "#8F653E")
STEEL = ("steel", "#44494F")
RED = ("painted_metal", "#9C342B")
PAPER = ("fabric", "#EFE7D2")
LED = ("light", "#FFAA2B")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth_base", 840, 560, 60), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cab_floor", 840, 560, 36), *WOOD), z=60))
    parts.append(s3d.at(s3d.material(s3d.box("cab_back", 840, 36, 1820), *WOOD), y=262, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("cab_side_l", 36, 560, 1820), *WOOD), x=-402, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("cab_side_r", 36, 560, 1820), *WOOD), x=402, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("cab_top", 860, 580, 40), *WOOD), z=1880))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_1", 768, 500, 28), *WOOD), y=10, z=697))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_2", 768, 500, 28), *WOOD), y=10, z=1297))
    with s3d.facets(10):
        for i, bx in enumerate((-210, -145, -80), 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"bp_roll_{i}", 48, 420), *PAPER), x=bx, y=-190, z=1349, rx=-90))
    parts.append(s3d.at(s3d.material(s3d.box("door_main", 756, 32, 1183), *WOOD), y=-264, z=96))
    parts.append(s3d.at(s3d.material(s3d.box("door_brace_top", 716, 22, 55), *STEEL), y=-286, z=1169))
    parts.append(s3d.at(s3d.material(s3d.box("door_brace_bot", 716, 22, 55), *STEEL), y=-286, z=156))
    parts.append(s3d.at(s3d.material(s3d.box("codelock_box", 110, 44, 155), *STEEL), x=210, y=-302, z=627))
    parts.append(s3d.at(s3d.material(s3d.box("codelock_led", 42, 14, 24), *LED), x=210, y=-324, z=739))
    parts.append(s3d.at(s3d.material(s3d.box("rim_back", 860, 24, 55), *STEEL), y=280, z=1920))
    parts.append(s3d.at(s3d.material(s3d.box("rim_l", 24, 580, 55), *STEEL), x=-420, z=1920))
    parts.append(s3d.at(s3d.material(s3d.box("rim_r", 24, 580, 55), *STEEL), x=420, z=1920))
    parts.append(s3d.at(s3d.material(s3d.box("side_rack_bar", 28, 440, 32), *STEEL), x=438, z=1640))
    parts.append(s3d.at(s3d.material(s3d.box("side_tool_axe", 20, 42, 420), *WOOD), x=450, y=-60, z=1360))
    return s3d.assembly("tc_tall_workshop", *parts)
