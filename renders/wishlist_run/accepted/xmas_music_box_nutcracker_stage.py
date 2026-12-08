"""Wooden theater music box with ballet stage, curtains, and spinning brass turntable."""
import sand3d as s3d

OAK = ("oak", "#5C3A21")
VELVET = ("velvet", "#B82525")
BRASS = ("brass", "#D4A843")
WHITE = ("snow", "#F4F6F8")
BLUE = ("painted_metal", "#2A5282")

WIDTH = 240
DEPTH = 190
HEIGHT = 260


def build():
    parts = []
    # Oak base plinth (240 x 190 x 24 at z=0)
    plinth = s3d.at(s3d.material(s3d.box("oak_plinth", WIDTH, DEPTH, 24), *OAK), z=0)
    parts.append(plinth)

    # Proscenium arch: left & right oak columns + top lintel (z=24..260)
    col_l = s3d.at(s3d.material(s3d.box("proscenium_left", 28, 36, 236), *OAK), x=-106, y=20, z=24)
    col_r = s3d.at(s3d.material(s3d.box("proscenium_right", 28, 36, 236), *OAK), x=106, y=20, z=24)
    lintel = s3d.at(s3d.material(s3d.box("proscenium_lintel", WIDTH, 36, 28), *OAK), y=20, z=232)
    parts.extend([col_l, col_r, lintel])

    # Velvet draped curtains on left & right
    curt_l = s3d.at(s3d.material(s3d.box("velvet_curtain_left", 42, 24, 208), *VELVET), x=-64, y=20, z=24)
    curt_r = s3d.at(s3d.material(s3d.box("velvet_curtain_right", 42, 24, 208), *VELVET), x=64, y=20, z=24)
    parts.extend([curt_l, curt_r])

    # Brass turntable + miniature ballerina & nutcracker on revolute joint `stage_spin`
    with s3d.facets(8):
        turntable = s3d.at(s3d.material(s3d.cylinder("brass_turntable", 110, 16), *BRASS), y=-10, z=24)
        # Miniature ballerina (left)
        ballerina_skirt = s3d.at(s3d.material(s3d.cone("ballerina_skirt", 36, 44, d2=14), *WHITE), x=-22, y=-10, z=40)
        ballerina_torso = s3d.at(s3d.material(s3d.box("ballerina_torso", 16, 16, 32), *WHITE), x=-22, y=-10, z=84)
        # Miniature nutcracker soldier (right)
        nutcracker_body = s3d.at(s3d.material(s3d.box("nutcracker_body", 32, 24, 64), *BLUE), x=22, y=-10, z=40)
        nutcracker_head = s3d.at(s3d.material(s3d.box("nutcracker_head", 24, 22, 26), *WHITE), x=22, y=-10, z=104)
        nutcracker_hat = s3d.at(s3d.material(s3d.box("nutcracker_hat", 26, 24, 34), *OAK), x=22, y=-10, z=130)

    stage_group = s3d.group(
        "stage_spin_group",
        turntable,
        ballerina_skirt,
        ballerina_torso,
        nutcracker_body,
        nutcracker_head,
        nutcracker_hat,
    )
    parts.append(s3d.joint("stage_spin", stage_group, on=s3d.bbox(plinth, "+Z"), kind="revolute", axis="Z", range=(0, 360)))

    return s3d.assembly("xmas_music_box_nutcracker_stage", *parts)
