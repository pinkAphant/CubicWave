"""Field dual-burner propane camp stove on folding steel stand with tank 960x620x940 mm."""
import sand3d as s3d

STEEL = ("painted_metal", "#4C5C50")
TANK = ("painted_metal", "#C6C2B4")
GRATE = ("steel", "#34383C")
FLAME = ("light", "#48C8FF")


def build():
    parts = []
    for sx in (-360, 360):
        for sy in (-220, 220):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 36, 36, 740), *GRATE), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stove_body", 860, 520, 140), *STEEL), z=740))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("burner_l", 220, 44), *FLAME), x=-210, z=880))
        parts.append(s3d.at(s3d.material(s3d.cylinder("burner_r", 220, 44), *FLAME), x=210, z=880))
        parts.append(s3d.at(s3d.material(s3d.cylinder("propane_tank", 320, 520), *TANK), x=0, z=40))
    return s3d.assembly("campfire_propane_stove", *parts)
