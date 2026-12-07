"""Rust Tier 1 wooden crafting workbench with hand vise, tool shelf, and lamp 1560x780x1460 mm."""
import sand3d as s3d

WOOD = ("oak", "#946A42")
FRAME = ("pine", "#7E5834")
IRON = ("steel", "#3D4248")
VISE = ("painted_metal", "#8C342B")
LAMP = ("light", "#FFE28A")


def build():
    parts = []
    for sx in (-710, 710):
        for sy in (-320, 320):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 74, 74, 840), *FRAME), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1440, 660, 36), *WOOD), z=240))
    parts.append(s3d.at(s3d.material(s3d.box("bench_top", 1560, 780, 60), *WOOD), z=840))
    parts.append(s3d.at(s3d.material(s3d.box("back_board", 1500, 36, 520), *WOOD), y=360, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("vise", 180, 220, 130), *VISE), x=-600, y=-310, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_bar", 480, 90, 48), *LAMP), y=250, z=1400))
    return s3d.assembly("wb_tier1_scrap_wood", *parts)
