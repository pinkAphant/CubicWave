"""Rolling steel welder repair cart with caster wheels and gas cylinder 1280x680x1080 mm."""
import sand3d as s3d

FRAME = ("painted_metal", "#9C342B")
STEEL = ("steel", "#3C4147")
TANK = ("painted_metal", "#3D6A4A")
WHEEL = ("rubber", "#242629")


def build():
    parts = []
    with s3d.facets(10):
        for sx in (-550, 550):
            for sy in (-250, 250):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"wheel_{sx}_{sy}", 90, 44), *WHEEL), x=sx, y=sy, z=45, rx=90))
    for sx in (-575, 575):
        for sy in (-275, 275):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 64, 64, 750), *FRAME), x=sx, y=sy, z=90))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1170, 570, 34), *STEEL), z=310))
    parts.append(s3d.at(s3d.material(s3d.box("bench_top", 1280, 680, 56), *STEEL), z=840))
    parts.append(s3d.at(s3d.material(s3d.box("vise_base", 180, 220, 120), *FRAME), x=-480, y=-250, z=896))
    parts.append(s3d.at(s3d.material(s3d.box("vise_jaw", 180, 56, 130), *FRAME), x=-480, y=-380, z=906))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("gas_tank", 210, 740), *TANK), x=460, z=344))
    return s3d.assembly("repair_welder_cart", *parts)
