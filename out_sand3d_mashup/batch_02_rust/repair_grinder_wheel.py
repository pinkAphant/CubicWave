"""Benchtop grinder repair station with dual abrasive wheels and spark shield 1500x740x1240 mm."""
import sand3d as s3d

STEEL = ("steel", "#444A52")
TOP = ("oak", "#926A44")
MOTOR = ("painted_metal", "#2E5B7A")
WHEEL = ("rock", "#8A8C8E")
LAMP = ("light", "#FFDC84")


def build():
    parts = []
    for sx in (-685, 685):
        for sy in (-305, 305):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 64, 64, 840), *STEEL), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1390, 630, 34), *TOP), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("bench_top", 1500, 740, 56), *TOP), z=840))
    parts.append(s3d.at(s3d.material(s3d.box("grinder_motor", 240, 180, 180), *MOTOR), x=240, z=896))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("grind_wheel_l", 200, 44), *WHEEL), x=80, z=1006, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("grind_wheel_r", 200, 44), *WHEEL), x=360, z=1006, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_arm", 32, 260, 32), *STEEL), y=220, z=1180))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_bar", 540, 80, 44), *LAMP), y=110, z=1140))
    return s3d.assembly("repair_grinder_wheel", *parts)
