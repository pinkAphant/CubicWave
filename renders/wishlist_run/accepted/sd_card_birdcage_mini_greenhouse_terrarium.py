"""sd_card_birdcage_mini_greenhouse_terrarium: 340x240x380 mm glass house wedding card terrarium seated at z=0.

`brass` (#B88A38) pitched-roof glass house (`s3d.facets(6)`) with hinged roof flap (`s3d.joint('roof_hinge', ...)`), `fabric` (#F8F4EE) greeting cards, and `leaf` (#4E7838) moss trim.
"""
import sand3d as s3d

BRASS = ("brass", "#B88A38")
GLASS = ("glass", "#DCEFF2")
FABRIC = ("fabric", "#F8F4EE")
LEAF = ("leaf", "#4E7838")

W, D, H = 340, 240, 380


def build():
    parts = []
    # brass base plinth
    plinth = s3d.at(s3d.material(s3d.box("brass_plinth", W, D, 24), *BRASS), z=0)
    parts.append(plinth)
    # six-facet brass corner posts + top rails of the glass house
    for sx in (-1, 1):
        for sy in (-1, 1):
            post = s3d.at(s3d.material(s3d.box(f"corner_post_{sx}_{sy}", 16, 16, 200), *BRASS),
                          x=sx * (W / 2 - 8), y=sy * (D / 2 - 8), z=24)
            parts.append(post)
    for sy in (-1, 1):
        rail = s3d.at(s3d.material(s3d.box(f"top_rail_{sy}", W, 16, 16), *BRASS),
                      y=sy * (D / 2 - 8), z=208)
        parts.append(rail)
    for sx in (-1, 1):
        rail = s3d.at(s3d.material(s3d.box(f"side_rail_{sx}", 16, D - 32, 16), *BRASS),
                      x=sx * (W / 2 - 8), z=208)
        parts.append(rail)
    # glass walls (front wall split around the card slot)
    wall_h = 184
    back = s3d.at(s3d.material(s3d.box("glass_back", W - 32, 10, wall_h), *GLASS),
                  y=D / 2 - 11, z=24)
    front_l = s3d.at(s3d.material(s3d.box("glass_front_l", 120, 10, wall_h), *GLASS),
                     x=-100, y=-(D / 2 - 11), z=24)
    front_r = s3d.at(s3d.material(s3d.box("glass_front_r", 120, 10, wall_h), *GLASS),
                     x=100, y=-(D / 2 - 11), z=24)
    front_top = s3d.at(s3d.material(s3d.box("glass_front_top", 80, 10, 84), *GLASS),
                       y=-(D / 2 - 11), z=208)
    sides = []
    for sx in (-1, 1):
        sides.append(s3d.at(s3d.material(s3d.box(f"glass_side_{sx}", 10, D - 32, wall_h), *GLASS),
                            x=sx * (W / 2 - 11), z=24))
    parts += [back, front_l, front_r, front_top] + sides
    # moss trim ring on the plinth top
    moss = s3d.at(s3d.material(s3d.box("moss_trim", W - 40, D - 40, 14), *LEAF), z=24)
    parts.append(moss)
    # fabric greeting cards standing in the moss
    for i, cx in enumerate((-90, 0, 90)):
        card = s3d.at(s3d.material(s3d.box(f"greeting_card_{i}", 70, 10, 110), *FABRIC),
                      x=cx, y=20, z=38, rz=(i - 1) * 12)
        parts.append(card)
    # hinged pitched-roof flap: two brass slopes + glass gable ends
    slope_l = s3d.at(s3d.material(s3d.box("roof_slope_l", W / 2 + 10, D + 10, 14), *BRASS),
                     x=-W / 4, z=224, ry=-32)
    slope_r = s3d.at(s3d.material(s3d.box("roof_slope_r", W / 2 + 10, D + 10, 14), *BRASS),
                     x=W / 4, z=224, ry=32)
    gable_l = s3d.at(s3d.material(s3d.box("gable_glass_l", 10, D - 32, 120), *GLASS),
                     x=-W / 2 + 11, z=208)
    gable_r = s3d.at(s3d.material(s3d.box("gable_glass_r", 10, D - 32, 120), *GLASS),
                     x=W / 2 - 11, z=208)
    ridge = s3d.at(s3d.material(s3d.box("roof_ridge", 24, D + 10, 16), *BRASS), z=364)
    roof = s3d.group("roof_flap", slope_l, slope_r, gable_l, gable_r, ridge)
    s3d.joint("roof_hinge", roof, on=s3d.bbox(plinth, "+Y+Z"), kind="revolute", axis="X", range=(0, 95))
    parts.append(roof)
    return s3d.assembly("sd_card_birdcage_mini_greenhouse_terrarium", *parts)
