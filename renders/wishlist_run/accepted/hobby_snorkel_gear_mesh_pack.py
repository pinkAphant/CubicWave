"""Snorkel mask, J-tube snorkel, and short swim fins on a mesh bag (480x240x110 mm)."""
import sand3d as s3d

RUBBER = ("rubber", "#38B6FF")
GLASS = ("glass", "#E6F4FA")
PLASTIC = ("plastic", "#FFCA3A")
MESH = ("fabric", "#2A2E33")


def build():
    parts = []
    # Mesh bag base
    parts.append(s3d.material(s3d.box("mesh_bag_base", 480, 240, 12), *MESH))
    # Mask skirt + lens + strap
    parts.append(s3d.at(s3d.material(s3d.box("mask_skirt", 170, 110, 42), *RUBBER), x=-130, y=20, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("mask_lens", 140, 80, 14), *GLASS), x=-130, y=20, z=54))
    parts.append(s3d.at(s3d.material(s3d.box("mask_strap", 200, 18, 26), *RUBBER), x=-130, y=85, z=20))
    # J-tube snorkel
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("snorkel_tube", 26, 200), *PLASTIC), x=10, y=-60, z=12))
        parts.append(s3d.at(s3d.material(s3d.cylinder("snorkel_elbow", 26, 70), *PLASTIC), x=10, y=-60, z=200, ry=90))
    # Two short swim fins
    for i, fx in enumerate((110, 190)):
        parts.append(s3d.at(s3d.material(s3d.box(f"fin_blade_{i}", 70, 150, 16), *RUBBER), x=fx, y=-20, z=12))
        parts.append(s3d.at(s3d.material(s3d.box(f"fin_footpocket_{i}", 60, 60, 24), *RUBBER), x=fx, y=70, z=12))
    return s3d.assembly("hobby_snorkel_gear_mesh_pack", *parts)
