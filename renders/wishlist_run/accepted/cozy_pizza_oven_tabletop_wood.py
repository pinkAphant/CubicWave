"""Portable stainless-steel outdoor wood-fired pizza oven with chimney."""
import sand3d as s3d

STEEL = ("brushed_steel", "#2C3036")
CHROME = ("chrome", "#D8DEE6")
STONE = ("ceramic", "#E8E2D4")
BIRCH = ("birch", "#D4B080")


def build():
    parts = []
    # Four steel legs seated at z=0
    with s3d.facets(8):
        for lx in (-190, 190):
            for ly in (-250, 250):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"oven_leg_{lx}_{ly}", 28, 180), *STEEL), x=lx, y=ly, z=0))

    # Lower steel hearth deck at z=180..204
    parts.append(s3d.at(s3d.material(s3d.box("hearth_deck", 460, 580, 24), *STEEL), z=180))
    # Cordierite baking stone at z=204..224
    parts.append(s3d.at(s3d.material(s3d.box("baking_stone", 420, 520, 20), *STONE), z=204))

    # Arched steel oven shell (hollowed via s3d.cut) at z=204..380
    shell_outer = s3d.at(s3d.material(s3d.box("oven_shell_outer", 460, 580, 176), *STEEL), z=204)
    shell_cav = s3d.at(s3d.box("oven_shell_cav", 380, 500, 116), x=0, y=-40, z=204)
    parts.append(s3d.cut(shell_outer, shell_cav))

    # Tall chrome flue stack rising to z=680
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("flue_stack", 110, 300), *CHROME), x=120, y=160, z=380))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flue_cap", 140, 16), *CHROME), x=120, y=160, z=680))

    # Birch pizza peel resting on hearth
    parts.append(s3d.at(s3d.material(s3d.box("pizza_peel", 240, 320, 14), *BIRCH), x=-260, y=-120, z=204))
    parts.append(s3d.at(s3d.material(s3d.box("peel_handle", 32, 140, 14), *BIRCH), x=-260, y=-340, z=204))

    return s3d.assembly("cozy_pizza_oven_tabletop_wood", *parts)
