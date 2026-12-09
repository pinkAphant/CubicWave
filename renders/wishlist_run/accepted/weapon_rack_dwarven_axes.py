"""Dwarven Battleaxe Floor Rack 1120x420x1380 mm seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#6B462A")
STEEL = ("steel", "#8C96A0")
BRASS = ("brass", "#C89844")


def build():
    parts = []
    # Heavy bolted oak A-frame trestle
    for sx in (-480, 480):
        parts.append(s3d.at(s3d.material(s3d.box(f"foot_{sx}", 120, 420, 60), *OAK), x=sx, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}", 80, 80, 1320), *OAK), x=sx, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("crossbar", 1040, 60, 80), *OAK), z=1180))
    parts.append(s3d.at(s3d.material(s3d.box("lower_bar", 1040, 50, 60), *OAK), z=420))

    # Four double-bitted war axes
    for i, ax in enumerate((-360, -120, 120, 360)):
        parts.append(s3d.at(s3d.material(s3d.box(f"haft_{i}", 36, 36, 1120), *OAK), x=ax, y=-20, z=120))
        parts.append(s3d.at(s3d.material(s3d.box(f"blade_{i}", 180, 24, 220), *STEEL), x=ax, y=-20, z=1040))
        parts.append(s3d.at(s3d.material(s3d.box(f"collar_{i}", 60, 60, 80), *BRASS), x=ax, y=-20, z=1000))
    return s3d.assembly("weapon_rack_dwarven_axes", *parts)
