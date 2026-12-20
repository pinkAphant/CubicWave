"""Royal cobalt and leaf-gold industrial electric arc furnace."""
import sand3d as s3d

COBALT = ("painted_metal", "#1B3B8C")
GOLD = ("brass", "#E0B441")
COPPER = ("copper", "#C0723C")
STEEL = ("steel", "#343A40")
ARC = ("light", "#FFE45E")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("furnace_plinth", 750, 800, 120), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("furnace_body", 690, 740, 820), *COBALT), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("furnace_crown", 750, 800, 120), *GOLD), z=940))
    parts.append(s3d.at(s3d.material(s3d.box("arc_core", 220, 120, 220), *ARC), y=-380, z=420))
    with s3d.facets(8):
        for cx in (-260, 260):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"copper_coil_{cx}", 120, 520), *COPPER), x=cx, y=-390, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("control_box", 180, 120, 260), *GOLD), x=240, y=-420, z=240))
    return s3d.assembly("c12_cgold_electric_furnace", *parts)
