"""Gift-wrapped chocolate bunny Easter basket seated at z=0 (340x280x360 mm)."""
import sand3d as s3d

PINE = ("pine", "#D2AA6E")
LEAF = ("leaf", "#9EE878")
CHOC = ("plastic", "#5A321E")
PINK = ("glossy_plastic", "#F488AC")


def build():
    parts = []
    # slotted wood crate: floor + 4 walls
    parts.append(s3d.material(s3d.box("crate_floor", 340, 280, 20), *PINE))
    parts.append(s3d.at(s3d.material(s3d.box("crate_wall_front", 340, 20, 120), *PINE), y=-130, z=20))
    parts.append(s3d.at(s3d.material(s3d.box("crate_wall_back", 340, 20, 120), *PINE), y=130, z=20))
    parts.append(s3d.at(s3d.material(s3d.box("crate_wall_left", 20, 240, 120), *PINE), x=-160, z=20))
    parts.append(s3d.at(s3d.material(s3d.box("crate_wall_right", 20, 240, 120), *PINE), x=160, z=20))
    # shredded grass fill
    parts.append(s3d.at(s3d.material(s3d.box("grass_fill", 300, 240, 40), *LEAF), z=20))
    # chocolate bunny: body, head, ears
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("bunny_body", 110), *CHOC), x=-40, z=60))
        parts.append(s3d.at(s3d.material(s3d.sphere("bunny_head", 76), *CHOC), x=-40, z=150))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bunny_ear_l", 26, 90), *CHOC), x=-62, z=200))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bunny_ear_r", 26, 90), *CHOC), x=-18, z=200))
        # foil collar
        parts.append(s3d.at(s3d.material(s3d.cylinder("foil_collar", 60, 16), *PINK), x=-40, z=140))
        # foil eggs
        parts.append(s3d.at(s3d.material(s3d.sphere("foil_egg_1", 44), *PINK), x=70, y=-40, z=60))
        parts.append(s3d.at(s3d.material(s3d.sphere("foil_egg_2", 44), *PINK), x=90, y=50, z=60))
    return s3d.assembly("sd_easter_basket_chocolate_bunny_hamper", *parts)
