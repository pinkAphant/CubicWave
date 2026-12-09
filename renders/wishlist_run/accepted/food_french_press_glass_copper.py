"""Copper-framed borosilicate glass French press coffee maker (140x110x220 mm)."""
import sand3d as s3d

GLASS = ("glass", "#e6f4fa")
COPPER = ("copper", "#c87338")
COFFEE = ("water", "#3a2214")
HANDLE = ("plastic", "#1e2024")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("carafe_base", 110, 12), *COPPER), z=0))
        parts.append(s3d.at(s3d.material(s3d.tube("glass_carafe", 108, 96, 150), *GLASS), z=12))
        parts.append(s3d.at(s3d.material(s3d.cylinder("brewed_coffee", 94, 108), *COFFEE), z=14))
        parts.append(s3d.at(s3d.material(s3d.cylinder("copper_lid", 116, 14), *COPPER), z=162))
        parts.append(s3d.at(s3d.material(s3d.cylinder("plunger_rod", 12, 44), *COPPER), z=176))
        parts.append(s3d.at(s3d.material(s3d.cylinder("plunger_knob", 34, 14), *HANDLE), z=206))
    # Copper cage uprights + handle
    for i, (cx, cy) in enumerate([(-48, 0), (48, 0), (0, -48), (0, 48)]):
        parts.append(s3d.at(s3d.material(s3d.box(f"cage_bar_{i}", 10, 10, 150), *COPPER), x=cx, y=cy, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("press_handle", 18, 22, 110), *HANDLE), x=62, z=60))
    return s3d.assembly("food_french_press_glass_copper", *parts)
