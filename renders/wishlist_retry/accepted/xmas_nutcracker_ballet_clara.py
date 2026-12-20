"""Seated ballet princess Clara holding a tiny nutcracker (130x120x330mm)."""
import sand3d as s3d

BRASS = ("brass", "#D4A843")
PINK = ("velvet", "#F472B6")
SKIN = ("ceramic", "#F2C6A0")
OAK = ("oak", "#5C3A21")
RED = ("painted_metal", "#C92A2A")


def build():
    with s3d.facets(8):
        plinth = s3d.at(s3d.material(s3d.cylinder("gilded_plinth", 120, 20), *BRASS), z=0)
        skirt = s3d.at(s3d.material(s3d.cone("tutu_skirt", 120, 100, d2=52), *PINK), z=20)
        torso = s3d.at(s3d.material(s3d.cylinder("pink_torso", 52, 70), *PINK), z=120)
        head = s3d.at(s3d.material(s3d.sphere("clara_head", 60), *SKIN), z=190)
        hair = s3d.at(s3d.material(s3d.sphere("oak_ringlets", 64), *OAK), z=210)
        bun = s3d.at(s3d.material(s3d.sphere("hair_bun", 34), *OAK), y=26, z=230)
        # extended arm holding tiny nutcracker
        arm = s3d.at(s3d.material(s3d.box("extended_arm", 20, 20, 60), *SKIN), x=42, y=-10, z=150)
        mini = s3d.at(s3d.material(s3d.box("mini_nutcracker", 22, 22, 44), *RED), x=42, y=-10, z=96)
        mini_head = s3d.at(s3d.material(s3d.sphere("mini_nutcracker_head", 20), *SKIN), x=42, y=-10, z=140)
    return s3d.assembly("xmas_nutcracker_ballet_clara", plinth, skirt, torso, head, hair, bun, arm, mini, mini_head)
