"""Traditional ceramic matcha bowl with bamboo chasen whisk and scoop on tray."""
import sand3d as s3d

OAK = ("oak", "#8C522B")
CERAMIC = ("ceramic", "#3A6B54")
MATCHA = ("water", "#4CA64C")
PINE = ("pine", "#D9B378")


def build():
    parts = []
    # Serving board seated at z=0
    board = s3d.at(s3d.material(s3d.box("oak_serving_board", 240, 180, 14), *OAK), z=0)
    parts.append(board)

    with s3d.facets(12):
        # Hollowed ceramic chawan matcha bowl
        bowl_outer = s3d.at(s3d.cone("chawan_bowl", 96, 86, d2=148), x=-42, y=10, z=14)
        bowl_cut = s3d.at(s3d.cone("chawan_cavity", 68, 72, d2=126), x=-42, y=10, z=32)
        bowl = s3d.cut(bowl_outer, bowl_cut)
        parts.append(s3d.material(bowl, *CERAMIC))

        # Frothy matcha liquid inside bowl
        matcha = s3d.at(s3d.cylinder("frothy_matcha", 118, 16), x=-42, y=10, z=62)
        parts.append(s3d.material(matcha, *MATCHA))

        # Bamboo chasen whisk handle + tines
        whisk_handle = s3d.at(s3d.cylinder("chasen_handle", 26, 56), x=76, y=-24, z=14)
        whisk_tines = s3d.at(s3d.cone("chasen_tines", 22, 44, d2=42), x=76, y=-24, z=70)
        parts.extend([s3d.material(whisk_handle, *PINE), s3d.material(whisk_tines, *PINE)])

        # Bamboo chashaku tea scoop
        scoop = s3d.at(s3d.box("chashaku_scoop", 14, 110, 10), x=76, y=34, z=14)
        parts.append(s3d.material(scoop, *PINE))

    return s3d.assembly("food_matcha_whisk_tea_set", *parts)
