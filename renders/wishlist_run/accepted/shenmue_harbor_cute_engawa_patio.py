"""Cute raised wooden engawa patio deck with stepping stone, low rail, and ceramic lantern."""
import sand3d as s3d

WOOD = ("oak", "#8C5A34")
TEAL = ("painted_metal", "#3B7A75")
TIN = ("brushed_steel", "#8C969E")
STONE = ("rock", "#7A7E82")
LANTERN = ("light", "#FFE296")


def build():
    parts = []
    # Main wooden deck frame seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("deck_frame", 450, 2200, 120), *WOOD), x=0, y=0, z=0))
    # Stepping stone slab on deck
    parts.append(s3d.at(s3d.material(s3d.box("stepping_stone", 340, 420, 40), *STONE), x=0, y=-680, z=120))
    # Low teal wooden rail on outer edge
    parts.append(s3d.at(s3d.material(s3d.box("rail_post_f", 44, 44, 420), *TEAL), x=-195, y=-1060, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("rail_post_b", 44, 44, 420), *TEAL), x=-195, y=1060, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("rail_top", 44, 2160, 44), *TEAL), x=-195, y=0, z=500))
    # Galvanized tin roof awning over back half
    parts.append(s3d.at(s3d.material(s3d.box("tin_awning", 450, 1100, 36), *TIN), x=0, y=550, z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("awning_post_f", 44, 44, 1000), *TEAL), x=-195, y=120, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("awning_post_b", 44, 44, 1000), *TEAL), x=-195, y=980, z=120))
    # Ceramic lantern on post
    parts.append(s3d.at(s3d.material(s3d.box("lantern_glow", 120, 120, 160), *LANTERN), x=-120, y=980, z=960))
    parts.append(s3d.at(s3d.material(s3d.box("lantern_cap", 150, 150, 36), *TIN), x=-120, y=980, z=1120))
    return s3d.assembly("shenmue_harbor_cute_engawa_patio", *parts)
