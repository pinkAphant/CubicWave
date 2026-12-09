"""Round tavern dice and goblet table with leather cup, ivory dice, and brass goblet."""
import sand3d as s3d

OAK = ("oak", "#684428")
LEATHER = ("leather", "#4E301E")
IVORY = ("ceramic", "#F2EAD8")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.cylinder("pedestal_foot", 420, 48), *OAK))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_column", 140, 652), *OAK), z=48))
        parts.append(s3d.at(s3d.material(s3d.cylinder("table_top", 780, 48), *OAK), z=700))

        # Leather dice cup (hollowed cylinder)
        cup_outer = s3d.at(s3d.cylinder("dice_cup_outer", 110, 120), x=-140, y=60, z=748)
        cup_cut = s3d.at(s3d.cylinder("dice_cup_cut", 86, 104), x=-140, y=60, z=768)
        parts.append(s3d.material(s3d.cut(cup_outer, cup_cut), *LEATHER))

        # Two ivory dice
        parts.append(s3d.at(s3d.material(s3d.box("die_1", 36, 36, 36), *IVORY), x=20, y=-40, z=748, rz=18))
        parts.append(s3d.at(s3d.material(s3d.box("die_2", 36, 36, 36), *IVORY), x=76, y=10, z=748, rz=-24))

        # Brass goblet
        parts.append(s3d.at(s3d.material(s3d.cylinder("goblet_foot", 96, 16), *BRASS), x=160, y=80, z=748))
        parts.append(s3d.at(s3d.material(s3d.cylinder("goblet_stem", 24, 64), *BRASS), x=160, y=80, z=764))
        parts.append(s3d.at(s3d.material(s3d.cone("goblet_cup", 64, 96, d2=110), *BRASS), x=160, y=80, z=828))

    return s3d.assembly("tavern_dice_goblet_table", *parts)
