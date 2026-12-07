"""Outdoor clay-and-stone chiminea patio oven with bulbous hearth 860x860x1480 mm."""
import sand3d as s3d

CLAY = ("ceramic", "#A66A4A")
BASE = ("steel", "#383C42")
EMBER = ("light", "#FF641C")


def build():
    parts = []
    for ang in (0, 120, 240):
        parts.append(s3d.at(s3d.material(s3d.box(f"leg_{ang}", 64, 64, 300), *BASE), y=-280, z=0, rz=ang))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.sphere("belly", 780), *CLAY), z=240))
        parts.append(s3d.at(s3d.material(s3d.cone("neck", 380, 520, d2=220), *CLAY), z=940))
        parts.append(s3d.at(s3d.material(s3d.box("mouth_glow", 280, 120, 260), *EMBER), y=-360, z=480))
    return s3d.assembly("campfire_stone_chiminea", *parts)
