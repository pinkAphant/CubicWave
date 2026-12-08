"""Gothic skeletal dragon-claw wine chalice with brass rim (95x95x195mm)."""
import sand3d as s3d

STEEL = ("brushed_steel", "#9EA5AC")
BONE = ("ceramic", "#E5E0D5")
BRASS = ("brass", "#D4A843")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cone("claw_foot", 95, 22, 68), *STEEL))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spine_stem", 24, 95), *BONE), z=22))
        parts.append(s3d.at(s3d.material(s3d.cone("cranium_cup", 34, 78, 95), *BONE), z=117))
        parts.append(s3d.at(s3d.material(s3d.torus("brass_rim", 95, 10), *BRASS), z=185))
    return s3d.assembly("hallow_skull_goblet_chalice", *parts)
