"""Triple-bank ground skid solar farm array with conduit manifold 2480x1220x1240 mm."""
import sand3d as s3d

STEEL = ("steel", "#3A3F45")
FRAME = ("aluminium", "#A4ACB4")
CELL = ("glass", "#1B3256")
PIPE = ("copper", "#B47040")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_f", 2480, 120, 90), *STEEL), y=-490, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("skid_b", 2480, 120, 90), *STEEL), y=490, z=0))
    for sx in (-820, 0, 820):
        parts.append(s3d.at(s3d.material(s3d.box(f"leg_f_{sx}", 70, 70, 520), *STEEL), x=sx, y=-420, z=90))
        parts.append(s3d.at(s3d.material(s3d.box(f"leg_b_{sx}", 70, 70, 960), *STEEL), x=sx, y=420, z=90))
        parts.append(s3d.at(s3d.material(s3d.box(f"frame_{sx}", 760, 1080, 56), *FRAME), x=sx, z=800, rx=-24))
        parts.append(s3d.at(s3d.material(s3d.box(f"cells_{sx}", 690, 1000, 20), *CELL), x=sx, z=848, rx=-24))
    parts.append(s3d.at(s3d.material(s3d.box("conduit", 2280, 60, 60), *PIPE), y=420, z=480))
    return s3d.assembly("solar_triple_skid", *parts)
