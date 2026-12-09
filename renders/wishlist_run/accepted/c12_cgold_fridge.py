"""Royal cobalt and leaf-gold armored industrial refrigerator."""
import sand3d as s3d

COBALT = ("painted_metal", "#1B3B8C")
GOLD = ("painted_metal", "#E0B441")
STEEL = ("brushed_steel", "#B8C2CC")
DARK = ("steel", "#23282D")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 750, 750, 80), *DARK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("main_body", 750, 750, 1770), *COBALT), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("freezer_door", 710, 36, 420), *GOLD), y=-372, z=1380))
    parts.append(s3d.at(s3d.material(s3d.box("main_door", 710, 36, 1220), *GOLD), y=-372, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("latch_handle", 48, 48, 320), *STEEL), x=280, y=-390, z=920))
    parts.append(s3d.at(s3d.material(s3d.box("vent_grille", 420, 24, 180), *DARK), y=372, z=220))
    return s3d.assembly("c12_cgold_fridge", *parts)
