"""Heavy gunsmith clamp bench with dual vises and reinforced steel legs 1680x800x1040 mm."""
import sand3d as s3d

TOP = ("walnut", "#6A4B34")
FRAME = ("steel", "#363A40")
VISE = ("painted_metal", "#96342C")
IRON = ("brushed_steel", "#687078")


def build():
    parts = []
    for sx in (-775, 775):
        for sy in (-335, 335):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 64, 64, 840), *FRAME), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1570, 690, 34), *TOP), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("bench_top", 1680, 800, 56), *TOP), z=840))
    parts.append(s3d.at(s3d.material(s3d.box("vise_base", 180, 220, 120), *VISE), x=-680, y=-310, z=896))
    parts.append(s3d.at(s3d.material(s3d.box("vise_jaw", 180, 56, 130), *VISE), x=-680, y=-440, z=906))
    parts.append(s3d.at(s3d.material(s3d.box("grinder_motor", 240, 180, 180), *FRAME), x=240, z=896))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("grind_wheel_l", 200, 44), *IRON), x=80, z=1006, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("grind_wheel_r", 200, 44), *IRON), x=360, z=1006, ry=90))
    return s3d.assembly("repair_heavy_clamp", *parts)
