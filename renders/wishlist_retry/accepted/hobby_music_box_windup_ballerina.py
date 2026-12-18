"""Open wooden wind-up jewelry music box with twirling figurine and brass comb cylinder."""
import sand3d as s3d

OAK = ("oak", "#9C6B3B")
VELVET = ("velvet", "#F28AB2")
CERAMIC = ("ceramic", "#F6F6F2")
BRASS = ("brass", "#E0B43E")

W, D, H = 150, 115, 110


def build():
    parts = []
    # Oak chest base (z=0..58)
    chest = s3d.at(s3d.material(s3d.box("music_box_chest", W, D, 58), *OAK), z=0)
    parts.append(chest)

    # Pink velvet lining inset on top of chest (z=58..66)
    lining = s3d.at(s3d.material(s3d.box("velvet_lining", W - 16, D - 16, 8), *VELVET), z=58)
    parts.append(lining)

    # Open oak lid hinged at back (y=+50, z=66..110)
    lid = s3d.at(s3d.material(s3d.box("music_box_lid", W, 16, 44), *OAK), y=50, z=66)
    parts.append(lid)

    # Brass comb cylinder inside chest (z=66..86)
    with s3d.facets(8):
        cylinder = s3d.at(s3d.material(s3d.cylinder("brass_comb_cylinder", 20, 64), *BRASS), x=-32, y=-10, z=66)
        parts.append(cylinder)

        # Side wind-up brass key
        key_shaft = s3d.at(s3d.material(s3d.cylinder("windup_key_shaft", 8, 18), *BRASS), x=75, y=0, z=32, ry=90)
        key_bow = s3d.at(s3d.material(s3d.box("windup_key_bow", 8, 24, 24), *BRASS), x=93, y=0, z=20)
        parts.extend([key_shaft, key_bow])

    # Tiny ceramic twirling figurine on velvet lining (z=66..110)
    with s3d.facets(8):
        figurine_skirt = s3d.at(s3d.material(s3d.cone("ceramic_figurine_skirt", 26, 24, d2=10), *CERAMIC), x=24, y=-10, z=66)
        figurine_torso = s3d.at(s3d.material(s3d.cylinder("ceramic_figurine_torso", 12, 14), *CERAMIC), x=24, y=-10, z=90)
        figurine_head = s3d.at(s3d.material(s3d.sphere("ceramic_figurine_head", 12), *CERAMIC), x=24, y=-10, z=98)
        parts.extend([figurine_skirt, figurine_torso, figurine_head])

    return s3d.assembly("hobby_music_box_windup_ballerina", *parts)
