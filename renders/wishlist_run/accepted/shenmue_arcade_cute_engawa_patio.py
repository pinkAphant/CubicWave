"""Faded mustard stucco and burgundy cute raised wooden engawa patio deck."""
import sand3d as s3d

MUSTARD = ("concrete", "#D4A84F")
BURGUNDY = ("painted_metal", "#7A2626")
WOOD = ("walnut", "#5E3A20")
STONE = ("rock", "#7A7C80")
LANTERN = ("light", "#FFE28A")


def build():
    parts = []
    # Raised wooden engawa deck (1200 x 2200 x 2200)
    parts.append(s3d.at(s3d.material(s3d.box("stucco_base", 1200, 2200, 180), *MUSTARD), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("engawa_deck", 1160, 2160, 60), *WOOD), z=180))
    # Stepping stone & low burgundy rail
    parts.append(s3d.at(s3d.material(s3d.box("stepping_stone", 420, 320, 40), *STONE), x=-280, y=-880, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("rail_post_l", 60, 60, 420), *BURGUNDY), x=-540, y=940, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("rail_post_r", 60, 60, 420), *BURGUNDY), x=540, y=940, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("rail_beam", 1140, 50, 50), *BURGUNDY), y=940, z=610))
    # Ceramic lantern on post
    parts.append(s3d.at(s3d.material(s3d.box("lantern_post", 60, 60, 640), *WOOD), x=480, y=-880, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("lantern_glow", 160, 160, 220), *LANTERN), x=480, y=-880, z=880))
    parts.append(s3d.at(s3d.material(s3d.box("lantern_cap", 200, 200, 40), *BURGUNDY), x=480, y=-880, z=1100))
    return s3d.assembly("shenmue_arcade_cute_engawa_patio", *parts)
