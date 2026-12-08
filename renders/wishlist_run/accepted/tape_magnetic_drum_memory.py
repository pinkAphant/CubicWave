"""Vintage cylindrical magnetic-drum memory unit seated at z=0 (760x760x1320 mm)."""
import sand3d as s3d

METAL = ("painted_metal", "#5C646C")
STEEL = ("brushed_steel", "#9EA4AA")
COPPER = ("copper", "#C67B48")


def build():
    parts = []
    with s3d.facets(18):
        parts.append(s3d.material(s3d.cylinder("drum_base", 760, 60), *METAL))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_enclosure", 620, 1080), *STEEL), z=60))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_cap", 660, 40), *METAL), z=1140))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_hub", 220, 140), *COPPER), z=1180))
    for i, (px, py) in enumerate(((-320, -320), (320, -320), (-320, 320), (320, 320))):
        parts.append(s3d.at(s3d.material(s3d.box(f"pedestal_post_{i}", 60, 60, 1200), *METAL), x=px, y=py, z=60))
    for i, bx in enumerate((-200, 0, 200)):
        parts.append(s3d.at(s3d.material(s3d.box(f"read_head_busbar_{i}", 30, 30, 1000), *COPPER), x=bx, y=-318, z=100))
    return s3d.assembly("tape_magnetic_drum_memory", *parts)
