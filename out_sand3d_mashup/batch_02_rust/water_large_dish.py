"""Large Rust galvanized tin dish water catcher on four-post stilts 2160x2160x2380 mm."""
import sand3d as s3d

WOOD = ("oak", "#8E643C")
DISH = ("painted_metal", "#727C84")
TANK = ("painted_metal", "#4C6A78")
PIPE = ("steel", "#454A50")


def build():
    parts = []
    for sx in (-940, 940):
        for sy in (-940, 940):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 84, 84, 1800), *WOOD), x=sx, y=sy, z=0))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cistern_tank", 1080, 1120), *TANK), z=40))
        parts.append(s3d.at(s3d.material(s3d.cone("catch_funnel", 702, 1020, d2=2080), *DISH), z=1360))
    parts.append(s3d.at(s3d.material(s3d.box("cross_rail_1", 1880, 60, 60), *WOOD), y=-940, z=1360))
    parts.append(s3d.at(s3d.material(s3d.box("cross_rail_2", 1880, 60, 60), *WOOD), y=940, z=1360))
    return s3d.assembly("water_large_dish", *parts)
