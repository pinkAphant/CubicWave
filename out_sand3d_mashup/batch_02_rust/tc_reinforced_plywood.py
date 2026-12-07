"""Reinforced plywood tool cupboard with steel corner brackets and top lip 900x580x1700 mm."""
import sand3d as s3d

WOOD = ("birch", "#C29C6C")
IRON = ("steel", "#3C4044")
RUST = ("painted_metal", "#7A452B")
PAPER = ("fabric", "#ECE4CE")
LED = ("light", "#39E65B")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth_base", 900, 580, 60), *IRON), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cab_floor", 900, 580, 36), *WOOD), z=60))
    parts.append(s3d.at(s3d.material(s3d.box("cab_back", 900, 36, 1600), *WOOD), y=272, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("cab_side_l", 36, 580, 1600), *WOOD), x=-432, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("cab_side_r", 36, 580, 1600), *WOOD), x=432, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("cab_top", 920, 600, 40), *WOOD), z=1660))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_1", 828, 520, 28), *WOOD), y=10, z=620))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_2", 828, 520, 28), *WOOD), y=10, z=1148))
    with s3d.facets(10):
        for i, bx in enumerate((-225, -160, -95), 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"bp_roll_{i}", 48, 440), *PAPER), x=bx, y=-200, z=1200, rx=-90))
    parts.append(s3d.at(s3d.material(s3d.box("door_left", 406, 30, 1504), *WOOD), x=-209, y=-275, z=96))
    parts.append(s3d.at(s3d.material(s3d.box("door_right", 406, 30, 1504), *WOOD), x=209, y=-275, z=96))
    parts.append(s3d.at(s3d.material(s3d.box("handle_l", 20, 36, 130), *IRON), x=-38, y=-304, z=783))
    parts.append(s3d.at(s3d.material(s3d.box("handle_r", 20, 36, 130), *IRON), x=38, y=-304, z=783))
    for sx in (-454, 454):
        for sz in (100, 1570):
            parts.append(s3d.at(s3d.material(s3d.box(f"brace_{sx}_{sz}", 22, 90, 80), *IRON), x=sx, y=-245, z=sz))
    parts.append(s3d.at(s3d.material(s3d.box("codelock_box", 110, 44, 155), *IRON), x=225, y=-312, z=788))
    parts.append(s3d.at(s3d.material(s3d.box("codelock_led", 42, 14, 24), *LED), x=225, y=-334, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("rim_back", 920, 24, 55), *IRON), y=290, z=1700))
    parts.append(s3d.at(s3d.material(s3d.box("rim_l", 24, 600, 55), *IRON), x=-450, z=1700))
    parts.append(s3d.at(s3d.material(s3d.box("rim_r", 24, 600, 55), *IRON), x=450, z=1700))
    parts.append(s3d.at(s3d.material(s3d.box("side_rack_bar", 28, 460, 32), *IRON), x=468, z=1420))
    parts.append(s3d.at(s3d.material(s3d.box("side_tool_axe", 20, 42, 420), *WOOD), x=480, y=-60, z=1140))
    return s3d.assembly("tc_reinforced_plywood", *parts)
