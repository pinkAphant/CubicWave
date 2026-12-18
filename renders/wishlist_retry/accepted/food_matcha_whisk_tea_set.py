"""Traditional ceramic matcha bowl with bamboo chasen whisk and scoop on tray."""
import sand3d as s3d

OAK = ("oak", "#8C522B")
CERAMIC = ("ceramic", "#3A6B54")
MATCHA = ("water", "#4CA64C")
PINE = ("pine", "#D9B378")


def build():
    parts = []
    # Serving board (240 x 180 x 16)
    board = s3d.at(s3d.material(s3d.box("oak_serving_board", 240, 180, 16), *OAK), z=0)
    parts.append(board)

    # Hollowed ceramic chawan bowl (d=130, h=85)
    with s3d.facets(12):
        chawan = s3d.at(s3d.material(s3d.cylinder("ceramic_chawan", 130, 85), *CERAMIC), x=-45, y=10, z=16)
        chawan_cut = s3d.at(s3d.cylinder("chawan_cavity", 110, 72), x=-45, y=10, z=32)
        chawan = s3d.cut(chawan, chawan_cut)
        parts.append(chawan)

        # Frothy matcha liquid inside bowl
        matcha = s3d.at(s3d.material(s3d.cylinder("frothy_matcha", 106, 42), *MATCHA), x=-45, y=10, z=32)
        parts.append(matcha)

        # Bamboo chasen whisk (d=42, h=95)
        whisk_base = s3d.at(s3d.material(s3d.cylinder("bamboo_whisk_base", 42, 28), *PINE), x=75, y=-35, z=16)
        whisk_top = s3d.at(s3d.material(s3d.cone("bamboo_whisk_tines", 42, 67, d2=24), *PINE), x=75, y=-35, z=44)
        parts.extend([whisk_base, whisk_top])

    return s3d.assembly("food_matcha_whisk_tea_set", *parts)
