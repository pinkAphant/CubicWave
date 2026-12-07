"""Salvaged cargo-crate tool cupboard with bolted scrap panels 880x600x1580 mm."""
import sand3d as s3d

WOOD = ("pine", "#A87E4F")
SCRAP = ("painted_metal", "#8A462C")
STEEL = ("steel", "#4D5258")
LOCK = ("brass", "#B58D3D")
PAPER = ("fabric", "#E5DCCA")


def build():
    parts = []
    # Four corner timber/steel legs
    for sx in (-395, 395):
        for sy in (-255, 255):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 70, 70, 90), *WOOD), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cab_floor", 880, 600, 36), *WOOD), z=90))
    parts.append(s3d.at(s3d.material(s3d.box("cab_back", 880, 36, 1450), *WOOD), y=282, z=90))
    parts.append(s3d.at(s3d.material(s3d.box("cab_side_l", 36, 600, 1450), *WOOD), x=-422, z=90))
    parts.append(s3d.at(s3d.material(s3d.box("cab_side_r", 36, 600, 1450), *WOOD), x=422, z=90))
    parts.append(s3d.at(s3d.material(s3d.box("cab_top", 900, 620, 40), *WOOD), z=1540))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_1", 808, 540, 28), *WOOD), y=10, z=597))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_2", 808, 540, 28), *WOOD), y=10, z=1076))
    with s3d.facets(10):
        for i, bx in enumerate((-220, -155, -90), 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"bp_roll_{i}", 48, 460), *PAPER), x=bx, y=-210, z=1128, rx=-90))
    parts.append(s3d.at(s3d.material(s3d.box("door_left", 396, 30, 1363), *WOOD), x=-204, y=-285, z=126))
    parts.append(s3d.at(s3d.material(s3d.box("door_right", 396, 30, 1363), *WOOD), x=204, y=-285, z=126))
    parts.append(s3d.at(s3d.material(s3d.box("handle_l", 20, 36, 130), *STEEL), x=-38, y=-314, z=742))
    parts.append(s3d.at(s3d.material(s3d.box("handle_r", 20, 36, 130), *STEEL), x=38, y=-314, z=742))
    for sx in (-444, 444):
        for sz in (130, 1450):
            parts.append(s3d.at(s3d.material(s3d.box(f"brace_{sx}_{sz}", 22, 90, 80), *STEEL), x=sx, y=-255, z=sz))
    parts.append(s3d.at(s3d.material(s3d.box("keylock_body", 86, 40, 110), *LOCK), x=220, y=-320, z=762))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("key_cylinder", 32, 26), *STEEL), x=220, y=-336, z=807, rx=-90))
    parts.append(s3d.at(s3d.material(s3d.box("side_rack_bar", 28, 480, 32), *STEEL), x=458, z=1300))
    parts.append(s3d.at(s3d.material(s3d.box("side_tool_axe", 20, 42, 420), *WOOD), x=470, y=-60, z=1020))
    return s3d.assembly("tc_salvage_crate_tc", *parts)
