"""Weighted walnut desk stand holding a docked box mod and two e-liquid dropper bottles."""
import sand3d as s3d

WALNUT = ("walnut", "#6A482E")
METAL = ("painted_metal", "#2E343C")
GLASS = ("glass", "#D4EEF4")
LIQUID = ("light", "#FFB84D")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Weighted walnut desk stand seated at z=0
    stand_base = s3d.at(s3d.material(s3d.box("desk_stand_base", 88, 76, 14), *WALNUT), z=0)
    parts.append(stand_base)

    # Docked painted_metal box mod on left
    with s3d.facets(8):
        mod_body = s3d.at(s3d.material(s3d.box("docked_box_mod", 34, 24, 108), *METAL), x=-22, y=6, z=14)
        mod_screen = s3d.at(s3d.material(s3d.box("mod_screen", 22, 4, 28), *LIQUID), x=-22, y=-7, z=68)
        mod_tank = s3d.at(s3d.material(s3d.cylinder("mod_tank", 22, 36), *GLASS), x=-22, y=6, z=122)
        mod_cap = s3d.at(s3d.material(s3d.cylinder("mod_cap", 24, 10), *BRASS), x=-22, y=6, z=158)
        parts.extend([mod_body, mod_screen, mod_tank, mod_cap])

    # Two spare glass e-liquid dropper bottles on right
    with s3d.facets(8):
        for i, bx in enumerate((12, 30)):
            bottle = s3d.at(s3d.material(s3d.cylinder(f"dropper_bottle_{i}", 16, 48), *GLASS), x=bx, y=-10, z=14)
            cap = s3d.at(s3d.material(s3d.cylinder(f"dropper_cap_{i}", 12, 18), *BRASS), x=bx, y=-10, z=62)
            parts.extend([bottle, cap])

    return s3d.assembly("box_mod_desk_stand", *parts)
