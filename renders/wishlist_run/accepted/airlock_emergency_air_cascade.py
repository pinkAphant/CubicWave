"""Four-bottle high-pressure breathing-air cascade rack."""
import sand3d as s3d

STEEL = ("steel", "#45494E")
YELLOW = ("painted_metal", "#D4A624")
COPPER = ("copper", "#C67B48")


def build():
    parts = []
    # Bolted steel rack frame (1050 x 540 x 1680)
    for sx in (-505, 505):
        for sy in (-250, 250):
            parts.append(s3d.at(s3d.material(s3d.box(f"upright_{sx}_{sy}", 40, 40, 1680), *STEEL), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("base_tray", 1050, 540, 40), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("mid_rail", 1050, 40, 40), *STEEL), y=-250, z=820))
    parts.append(s3d.at(s3d.material(s3d.box("top_rail", 1050, 40, 40), *STEEL), y=-250, z=1640))

    with s3d.facets(18):
        for i in range(4):
            cx = -360 + i * 240
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"bottle_{i}", 180, 1380), *YELLOW), x=cx, z=40))
            parts.append(s3d.at(s3d.material(s3d.cone(f"valve_{i}", 180, 120, d2=48), *STEEL), x=cx, z=1420))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pigtail_{i}", 24, 220), *COPPER), x=cx, y=-120, z=1520, rx=90))

    return s3d.assembly("airlock_emergency_air_cascade", *parts)
