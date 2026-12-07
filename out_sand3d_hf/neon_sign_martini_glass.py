"""Clear glass neon martini glass bar sign 440x65x580 mm on steel foot rail."""
import sand3d as s3d

WIDTH = 440
DEPTH = 65
HEIGHT = 580

STEEL = ("steel", "#2C3036")
GLASS = ("glass", "#D4EEF4")
PINK_NEON = ("light", "#FF44CC")
GREEN_NEON = ("light", "#44FF88")


def build():
    parts = []
    # Steel foot rail seated at z=0
    foot_rail = s3d.at(s3d.material(s3d.box("steel_foot_rail", WIDTH, DEPTH, 40), *STEEL), z=0)
    backing_glass = s3d.at(s3d.material(s3d.box("backing_glass_plate", WIDTH - 20, 8, HEIGHT - 40), *GLASS), z=40)
    parts.extend([foot_rail, backing_glass])

    # Glowing pink neon martini glass outline
    with s3d.facets(8):
        base_bar = s3d.at(s3d.material(s3d.cylinder("neon_martini_base", 16, 180), *PINK_NEON), x=-90, y=-12, z=90, ry=90)
        stem = s3d.at(s3d.material(s3d.cylinder("neon_martini_stem", 16, 200), *PINK_NEON), y=-12, z=90)
        rim_top = s3d.at(s3d.material(s3d.cylinder("neon_martini_rim", 16, 280), *PINK_NEON), x=-140, y=-12, z=480, ry=90)
        side_l = s3d.at(s3d.material(s3d.cylinder("neon_martini_side_l", 16, 235), *PINK_NEON), x=-70, y=-12, z=280, ry=-36)
        side_r = s3d.at(s3d.material(s3d.cylinder("neon_martini_side_r", 16, 235), *PINK_NEON), x=70, y=-12, z=280, ry=36)
        # Glowing green olive pick
        olive_pick = s3d.at(s3d.material(s3d.cylinder("neon_olive_pick", 12, 160), *GREEN_NEON), x=38, y=-14, z=390, ry=28)
        olive_orb = s3d.at(s3d.material(s3d.sphere("neon_olive_orb", 42), *GREEN_NEON), x=18, y=-14, z=430)
    parts.extend([base_bar, stem, rim_top, side_l, side_r, olive_pick, olive_orb])
    return s3d.assembly("neon_sign_martini_glass", *parts)
