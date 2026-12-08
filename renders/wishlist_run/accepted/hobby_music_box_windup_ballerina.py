"""Open wooden wind-up jewelry music box with twirling figurine and brass comb."""
import sand3d as s3d

OAK = ("oak", "#9C6B3B")
VELVET = ("velvet", "#F28AB2")
CERAMIC = ("ceramic", "#F6F6F2")
BRASS = ("brass", "#E0B43E")

W, D, H = 150, 115, 110


def build():
    parts = []
    # Open oak chest (150 x 115 x 68)
    chest_outer = s3d.at(s3d.material(s3d.box("music_box_chest", W, D, 68), *OAK), z=0)
    chest_cav = s3d.at(s3d.box("music_box_cavity", W - 20, D - 20, 56), z=14)
    chest = s3d.cut(chest_outer, chest_cav)
    parts.append(chest)

    # Velvet lining pad inside cavity
    velvet_pad = s3d.at(s3d.material(s3d.box("velvet_lining", W - 24, D - 24, 12), *VELVET), z=14)
    parts.append(velvet_pad)

    # Brass comb cylinder & wind-up key on side
    with s3d.facets(8):
        comb_cyl = s3d.at(s3d.material(s3d.cylinder("brass_comb_cylinder", 24, 64), *BRASS), x=-32, y=0, z=26, ry=90)
        parts.append(comb_cyl)
        key_shaft = s3d.at(s3d.material(s3d.cylinder("windup_key_shaft", 10, 22), *BRASS), x=75, y=0, z=34, ry=90)
        key_bow = s3d.at(s3d.material(s3d.torus("windup_key_bow", 24, 8), *BRASS), x=92, y=0, z=34, ry=90)
        parts.extend([key_shaft, key_bow])

    # Tiny ceramic twirling figurine on pedestal
    with s3d.facets(8):
        pedestal = s3d.at(s3d.material(s3d.cylinder("figurine_pedestal", 36, 14), *BRASS), x=18, y=0, z=26)
        skirt = s3d.at(s3d.material(s3d.cone("ballerina_skirt", 34, 32, d2=12), *CERAMIC), x=18, y=0, z=40)
        torso = s3d.at(s3d.material(s3d.cylinder("ballerina_torso", 14, 22), *CERAMIC), x=18, y=0, z=70)
        head = s3d.at(s3d.material(s3d.sphere("ballerina_head", 18), *CERAMIC), x=18, y=0, z=88)
        parts.extend([pedestal, skirt, torso, head])

    return s3d.assembly("hobby_music_box_windup_ballerina", *parts)
