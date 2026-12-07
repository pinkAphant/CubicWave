"""Barbed wooden sawhorse barricade wrapped with coiled razor wire 1920x960x1140 mm."""
import sand3d as s3d

WOOD = ("oak", "#8E643C")
WIRE = ("steel", "#4A5056")
BOLT = ("chrome", "#AEB6BE")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_f", 1760, 110, 44), *WOOD), y=-320, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("skid_b", 1760, 110, 44), *WOOD), y=320, z=0))
    for sx in (-740, 740):
        parts.append(s3d.at(s3d.material(s3d.box(f"leg_f_{sx}", 90, 90, 1060), *WOOD), x=sx, y=-320, z=24, rx=-22))
        parts.append(s3d.at(s3d.material(s3d.box(f"leg_b_{sx}", 90, 90, 1060), *WOOD), x=sx, y=320, z=24, rx=22))
    parts.append(s3d.at(s3d.material(s3d.box("top_rail", 1920, 120, 120), *WOOD), z=880))
    with s3d.facets(10):
        for cx in range(-720, 820, 280):
            parts.append(s3d.at(s3d.material(s3d.torus(f"wire_{cx}", 380, 24), *WIRE), x=cx, z=940, ry=90))
    return s3d.assembly("barricade_barbed_horse", *parts)
