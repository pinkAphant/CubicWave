"""Seated ballet princess Clara nutcracker figurine holding a mini nutcracker."""
import sand3d as s3d

BRASS = ("brass", "#D4A843")
PINK = ("velvet", "#F472B6")
SKIN = ("ceramic", "#F2C6A0")
OAK = ("oak", "#5C3A21")
RED = ("painted_metal", "#C92A2A")


def build():
    with s3d.facets(8):
        plinth = s3d.at(s3d.material(s3d.cylinder("gilded_plinth", 130, 18), *BRASS), z=0)
        skirt = s3d.at(s3d.material(s3d.cone("tutu_skirt", 118, 72, d2=48), *PINK), z=18)
        torso = s3d.at(s3d.material(s3d.cylinder("ceramic_torso", 56, 76), *SKIN), z=90)
        head = s3d.at(s3d.material(s3d.sphere("ceramic_head", 68), *SKIN), z=166)
        hair = s3d.at(s3d.material(s3d.cylinder("oak_ringlets", 72, 34), *OAK), z=218)
        bun = s3d.at(s3d.material(s3d.sphere("ringlet_bun", 36), *OAK), x=0, y=28, z=200)
        crown = s3d.at(s3d.material(s3d.cylinder("tiara_crown", 42, 22), *BRASS), z=252)

    # Arms holding a tiny red nutcracker figure
    arm_l = s3d.at(s3d.material(s3d.cylinder("arm_left", 18, 56), *SKIN), x=-32, y=-18, z=120, ry=35)
    arm_r = s3d.at(s3d.material(s3d.cylinder("arm_right", 18, 56), *SKIN), x=32, y=-18, z=120, ry=-35)
    mini_body = s3d.at(s3d.material(s3d.box("mini_nutcracker_body", 24, 20, 48), *RED), y=-48, z=96)
    mini_head = s3d.at(s3d.material(s3d.box("mini_nutcracker_head", 22, 20, 22), *SKIN), y=-48, z=144)

    return s3d.assembly(
        "xmas_nutcracker_ballet_clara",
        plinth, skirt, torso, head, hair, bun, crown,
        arm_l, arm_r, mini_body, mini_head,
    )
