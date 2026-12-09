"""Royal cobalt and leaf-gold double-door tool cupboard with blueprint cubby."""
import sand3d as s3d

COBALT = ("painted_metal", "#1B3B8C")
GOLD = ("brass", "#E0B441")
STEEL = ("steel", "#343A40")
PAPER = ("fabric", "#DCE4EC")

WIDTH = 500
DEPTH = 800
HEIGHT = 1450


def build():
    parts = []
    # Four corner feet at z=0..60
    for name, fx, fy in [
        ("foot_fl", -210, -360),
        ("foot_fr", 210, -360),
        ("foot_bl", -210, 360),
        ("foot_br", 210, 360),
    ]:
        parts.append(s3d.at(s3d.material(s3d.box(name, 60, 60, 60), *STEEL), x=fx, y=fy, z=0))

    # Hollowed cupboard carcass (z=60..1410)
    outer = s3d.at(s3d.material(s3d.box("cupboard_carcass", WIDTH, DEPTH, 1350), *COBALT), z=60)
    inner = s3d.at(s3d.box("cupboard_cavity", WIDTH - 48, DEPTH - 48, 1302), z=84)
    parts.append(s3d.cut(outer, inner))

    # Interior shelf
    parts.append(s3d.at(s3d.material(s3d.box("interior_shelf", WIDTH - 48, DEPTH - 48, 24), *COBALT), z=720))

    # Top gold-trimmed crown (z=1410..1450)
    parts.append(s3d.at(s3d.material(s3d.box("gold_crown_trim", WIDTH + 20, DEPTH + 20, 40), *GOLD), z=1410))

    # Twin front doors (y=-400)
    for side, dx in [("left", -112), ("right", 112)]:
        door = s3d.at(s3d.material(s3d.box(f"front_door_{side}", 216, 24, 1280), *COBALT), x=dx, y=-388, z=90)
        parts.append(door)

    # Gold padlock latch on right door
    parts.append(s3d.at(s3d.material(s3d.box("padlock_latch", 44, 24, 64), *GOLD), x=24, y=-412, z=720))

    # Side blueprint cubby with rolled blueprint
    cubby_outer = s3d.at(s3d.material(s3d.box("blueprint_cubby", 120, 220, 260), *COBALT), x=290, y=120, z=920)
    cubby_cut = s3d.at(s3d.box("cubby_cavity", 96, 196, 236), x=302, y=120, z=944)
    parts.append(s3d.cut(cubby_outer, cubby_cut))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("rolled_blueprint", 48, 220), *PAPER), x=290, y=10, z=980, rx=-90))

    return s3d.assembly("c12_cgold_tool_cupboard", *parts)
