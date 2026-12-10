"""Cute raised wooden engawa patio deck with stepping stone, low rail, and ceramic lantern."""
import sand3d as s3d

WOOD = ("walnut", "#5C3420")
DARK_WOOD = ("walnut", "#3A2014")
STONE = ("concrete", "#787A74")
AMBER = ("light", "#E8A838")
PAPER = ("fabric", "#F2E6C8")


def build():
    parts = []
    # Raised wooden engawa deck (1200 x 2200 x 220 mm)
    parts.append(s3d.at(s3d.material(s3d.box("engawa_deck", 1200, 2200, 220), *WOOD), z=0))
    # Stepping stone slab at front
    parts.append(s3d.at(s3d.material(s3d.box("stepping_stone", 480, 320, 48), *STONE), y=-1280, z=0))
    # Low wooden rail on left side
    parts.append(s3d.at(s3d.material(s3d.box("rail_post_f", 60, 60, 520), *DARK_WOOD), x=-560, y=-960, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("rail_post_b", 60, 60, 520), *DARK_WOOD), x=-560, y=960, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("rail_top", 56, 2000, 48), *WOOD), x=-560, z=700))
    # Ceramic lantern on back-right corner
    parts.append(s3d.at(s3d.material(s3d.box("lantern_base", 180, 180, 60), *DARK_WOOD), x=420, y=880, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("lantern_glow", 140, 140, 220), *AMBER), x=420, y=880, z=280))
    parts.append(s3d.at(s3d.material(s3d.box("lantern_cap", 200, 200, 48), *DARK_WOOD), x=420, y=880, z=500))
    return s3d.assembly("shenmue_alley_cute_engawa_patio", *parts)
