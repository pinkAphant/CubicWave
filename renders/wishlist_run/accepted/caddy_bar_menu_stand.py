"""Slotted oak weighted menu stand seated at z=0 holding an upright leather cocktail menu."""
import sand3d as s3d

OAK = ("oak", "#8C623C")
LEATHER = ("leather", "#6A3228")
CREAM = ("plastic", "#F2E9D8")


def build():
    base = s3d.at(s3d.material(s3d.box("stand_base", 160, 110, 24), *OAK), z=0)
    back = s3d.at(s3d.material(s3d.box("stand_back", 160, 18, 236), *OAK), y=46, z=24)
    lip = s3d.at(s3d.material(s3d.box("stand_front_lip", 160, 18, 42), *OAK), y=-46, z=24)
    side_l = s3d.at(s3d.material(s3d.box("stand_side_l", 18, 74, 120), *OAK), x=-71, y=0, z=24)
    side_r = s3d.at(s3d.material(s3d.box("stand_side_r", 18, 74, 120), *OAK), x=71, y=0, z=24)

    menu_cover = s3d.at(s3d.material(s3d.box("leather_menu_cover", 124, 14, 210), *LEATHER), y=14, z=24)
    menu_pages = s3d.at(s3d.material(s3d.box("menu_cream_pages", 112, 10, 196), *CREAM), y=2, z=32)

    return s3d.assembly(
        "caddy_bar_menu_stand",
        base, back, lip, side_l, side_r, menu_cover, menu_pages,
    )
