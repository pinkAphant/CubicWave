"""Pink Salt Crystal Pillar 680x680x1180 mm seated at z=0: stepped cubic halite blocks glowing with internal warmth."""
import sand3d as s3d

ROCK = ("rock", "#7A6E68")
SALT = ("marble", "#E8B8B0")
GLOW = ("light", "#FFAA98")


def build():
    parts = []
    with s3d.facets(6):
        parts.append(s3d.material(s3d.cone("rock_plinth", 680, 120, 520), *ROCK))
        parts.append(s3d.at(s3d.material(s3d.box("salt_base", 420, 420, 320), *SALT), z=120))
        parts.append(s3d.at(s3d.material(s3d.box("salt_mid", 320, 320, 340), *SALT), z=440))
        parts.append(s3d.at(s3d.material(s3d.box("salt_top", 220, 220, 300), *SALT), z=780))
        parts.append(s3d.at(s3d.material(s3d.wedge("salt_crown", 220, 220, 100, top=40), *SALT), z=1080))
        parts.append(s3d.at(s3d.material(s3d.box("inner_glow", 140, 140, 620), *GLOW), z=200))
    return s3d.assembly("crystal_node_salt_pillar", *parts)
