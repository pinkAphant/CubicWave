"""Royal cobalt and leaf-gold industrial electric arc furnace."""
import sand3d as s3d

COBALT = ("painted_metal", "#1B3B8C")
GOLD = ("brass", "#E0B441")
COPPER = ("copper", "#B86E3C")
DARK = ("steel", "#23262A")
ARC = ("light", "#FFE45E")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("furnace_plinth", 750, 800, 120), *DARK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("furnace_body", 680, 720, 760), *COBALT), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("furnace_crown", 720, 760, 120), *GOLD), z=880))
    parts.append(s3d.at(s3d.material(s3d.box("arc_core", 220, 120, 220), *ARC), x=-120, y=-380, z=380))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("copper_coil_1", 180, 120), *COPPER), x=220, y=-380, z=320, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("copper_coil_2", 180, 120), *COPPER), x=220, y=-380, z=560, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("exhaust_stack", 220, 300), *COBALT), x=180, y=180, z=1000))
    return s3d.assembly("c12_cgold_electric_furnace", *parts)
