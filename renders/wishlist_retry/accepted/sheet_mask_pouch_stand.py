import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 118, 36, 158
OAK = ("oak", "#9A6E42")
FOIL = ("brushed_steel", "#E8DCE4")


def build():
    base = s3d.at(s3d.material(s3d.box("oak_counter_holder", 118, 36, 18), *OAK), z=0)
    left = s3d.at(s3d.material(s3d.box("oak_left_cheek", 12, 36, 40), *OAK), x=-53, z=18)
    right = s3d.at(s3d.material(s3d.box("oak_right_cheek", 12, 36, 40), *OAK), x=53, z=18)
    pouch = s3d.at(s3d.material(s3d.box("foil_pouch", 94, 12, 132), *FOIL), z=18)
    seal = s3d.at(s3d.material(s3d.box("foil_top_seal", 94, 16, 8), *FOIL), z=150)
    return s3d.assembly("sheet_mask_pouch_stand", base, left, right, pouch, seal)
