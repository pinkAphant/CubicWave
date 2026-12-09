"""station_windshield_fluid_display — 780x480x1240 mm stepped metal display rack of washer fluid jugs."""
import sand3d as s3d

METAL = ("painted_metal", "#383C42")
FLUID = ("plastic", "#38A8E8")
CAP = ("plastic", "#F2F2EE")


def _jug(name, x, y, z):
    body = s3d.at(s3d.material(s3d.box(name + "_body", 150, 110, 240), *FLUID), x=x, y=y, z=z)
    neck = s3d.at(s3d.material(s3d.box(name + "_neck", 60, 60, 40), *FLUID), x=x, y=y, z=z + 240)
    cap = s3d.at(s3d.material(s3d.box(name + "_cap", 70, 70, 24), *CAP), x=x, y=y, z=z + 280)
    return s3d.group(name, body, neck, cap)


def build():
    parts = []
    for sx in (-370, 370):
        for sy in (-220, 220):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 40, 40, 1240), *METAL), x=sx, y=sy, z=0))
    for i, z in enumerate((120, 480, 840)):
        parts.append(s3d.at(s3d.material(s3d.box(f"shelf_{i}", 780, 480, 24), *METAL), z=z))
    for i, z in enumerate((144, 504, 864)):
        for j, x in enumerate((-250, 0, 250)):
            parts.append(_jug(f"jug_{i}_{j}", x, 0, z))
    return s3d.assembly("station_windshield_fluid_display", *parts)
