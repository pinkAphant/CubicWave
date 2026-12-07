"""Field cartography bench with blueprint scroll cubby and map weights 1560x820x1360 mm."""
import sand3d as s3d

WOOD = ("pine", "#AE8656")
FRAME = ("oak", "#7A5534")
BP = ("painted_metal", "#3068AA")
PAPER = ("fabric", "#EAE2CC")


def build():
    parts = []
    for sx in (-715, 715):
        for sy in (-345, 345):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 60, 60, 820), *FRAME), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stretcher_b", 1420, 44, 44), *FRAME), y=345, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("desk_top", 1560, 820, 48), *WOOD), z=820))
    parts.append(s3d.at(s3d.material(s3d.box("blueprint_sheet", 740, 520, 10), *BP), x=-120, y=-20, z=868))
    parts.append(s3d.at(s3d.material(s3d.box("back_hutch", 1460, 180, 440), *WOOD), y=310, z=868))
    with s3d.facets(10):
        for i, rx in enumerate((-360, -280, -200), 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"scroll_{i}", 54, 420), *PAPER), x=rx, y=270, z=908))
    return s3d.assembly("research_cartography", *parts)
