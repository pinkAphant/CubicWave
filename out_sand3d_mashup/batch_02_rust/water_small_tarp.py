"""Small Rust timber-frame tarp funnel rain catcher with plastic jug 1180x1180x1480 mm."""
import sand3d as s3d

WOOD = ("pine", "#A27A4E")
TARP = ("fabric", "#3A6B8C")
TANK = ("plastic", "#B4C2C8")
WATER = ("water", "#4AA8D8")


def build():
    parts = []
    for sx in (-450, 450):
        for sy in (-450, 450):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 84, 84, 1280), *WOOD), x=sx, y=sy, z=0))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cistern_tank", 560, 680), *TANK), z=40))
        parts.append(s3d.at(s3d.material(s3d.cone("catch_funnel", 364, 640, d2=1100), *TARP), z=840))
    parts.append(s3d.at(s3d.material(s3d.box("cross_rail_1", 900, 60, 60), *WOOD), y=-450, z=840))
    parts.append(s3d.at(s3d.material(s3d.box("cross_rail_2", 900, 60, 60), *WOOD), y=450, z=840))
    return s3d.assembly("water_small_tarp", *parts)
