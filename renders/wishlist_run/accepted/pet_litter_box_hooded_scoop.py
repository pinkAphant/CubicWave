"""Covered dome cat litter box with swinging flap door and side scoop."""
import sand3d as s3d

WHITE = ("plastic", "#F4F4F0")
GREEN = ("plastic", "#52796F")
FLAP = ("glass", "#DCE8EE")
SCOOP = ("plastic", "#38A3A5")


def build():
    parts = []
    # Deep green pan (540 x 420 x 180)
    pan_outer = s3d.at(s3d.material(s3d.box("litter_pan", 540, 420, 180), *GREEN), z=0)
    pan_cav = s3d.at(s3d.box("litter_pan_cav", 500, 380, 160), z=24)
    parts.append(s3d.cut(pan_outer, pan_cav))

    # White top hood (z=180..410)
    hood_outer = s3d.at(s3d.material(s3d.box("litter_hood", 540, 420, 230), *WHITE), z=180)
    hood_cav = s3d.at(s3d.box("litter_hood_cav", 500, 380, 210), z=170)
    parts.append(s3d.cut(hood_outer, hood_cav))

    # Translucent swinging flap door on front (-Y)
    parts.append(s3d.at(s3d.material(s3d.box("flap_door", 220, 16, 180), *FLAP), x=-60, y=-206, z=24))

    # Hanging litter scoop on side (+X)
    parts.append(s3d.at(s3d.material(s3d.box("scoop_handle", 18, 24, 140), *SCOOP), x=276, y=60, z=140))
    parts.append(s3d.at(s3d.material(s3d.box("scoop_cup", 24, 90, 60), *SCOOP), x=276, y=60, z=84))

    return s3d.assembly("pet_litter_box_hooded_scoop", *parts)
