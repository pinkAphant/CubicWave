"""Skull-Bowl Oil Lamp with brass saucer base and burning wick spout (260x320x360 mm)."""
import sand3d as s3d

BRASS = ("brass", "#C89844")
BONE = ("plastic", "#DFD8C8")
FLAME = ("light", "#FF9828")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("lamp_saucer", 260, 24), *BRASS), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("skull_reservoir", 180, 150), *BONE), z=24))
        parts.append(s3d.at(s3d.material(s3d.cone("skull_jaw", 160, 70, d2=110), *BONE), z=174))
        parts.append(s3d.at(s3d.material(s3d.wedge("wick_spout", 56, 110, 48), *BONE), y=-110, z=190))
        parts.append(s3d.at(s3d.material(s3d.cone("wick_flame", 34, 100, d2=0), *FLAME), y=-150, z=260))
    return s3d.assembly("dungeon_light_skull_oil_lamp", *parts)
