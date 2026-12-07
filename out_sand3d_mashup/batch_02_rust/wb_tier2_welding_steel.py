"""Rust Tier 2 steel welding workbench with gas tank, overhead hood, and grinder 1640x820x1680 mm."""
import sand3d as s3d

STEEL = ("painted_metal", "#4C5862")
FRAME = ("steel", "#363B40")
TANK = ("painted_metal", "#3E6B4C")
LAMP = ("light", "#FFF0B0")
VISE = ("painted_metal", "#A6382C")


def build():
    parts = []
    for sx in (-750, 750):
        for sy in (-340, 340):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 74, 74, 840), *FRAME), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1520, 700, 36), *STEEL), z=240))
    parts.append(s3d.at(s3d.material(s3d.box("bench_top", 1640, 820, 60), *STEEL), z=840))
    parts.append(s3d.at(s3d.material(s3d.box("hood_back", 1600, 44, 720), *FRAME), y=380, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("overhead_hood", 1600, 460, 64), *STEEL), y=180, z=1600))
    parts.append(s3d.at(s3d.material(s3d.box("work_light", 640, 90, 40), *LAMP), y=150, z=1560))
    parts.append(s3d.at(s3d.material(s3d.box("vise", 190, 220, 130), *VISE), x=-620, y=-320, z=900))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("weld_tank", 240, 1080), *TANK), x=620, z=0))
    return s3d.assembly("wb_tier2_welding_steel", *parts)
