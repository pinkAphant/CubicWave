"""Miniature stone crypt mausoleum with pitched gable roof and hinged iron door."""
import sand3d as s3d

CONCRETE = ("concrete", "#64676A")
STEEL = ("steel", "#23272C")
SLATE = ("rock", "#3B3F46")


def build():
    parts = []
    # Stone plinth base (1600 x 1900 x 120)
    plinth = s3d.at(s3d.material(s3d.box("crypt_plinth", 1600, 1900, 120), *CONCRETE), z=0)
    parts.append(plinth)

    # Hollowed ashlar walls (z=120..1720)
    wall_l = s3d.at(s3d.material(s3d.box("crypt_wall_left", 220, 1900, 1600), *CONCRETE), x=-690, z=120)
    wall_r = s3d.at(s3d.material(s3d.box("crypt_wall_right", 220, 1900, 1600), *CONCRETE), x=690, z=120)
    wall_b = s3d.at(s3d.material(s3d.box("crypt_wall_back", 1160, 220, 1600), *CONCRETE), y=840, z=120)
    front_l = s3d.at(s3d.material(s3d.box("crypt_front_left", 380, 220, 1600), *CONCRETE), x=-590, y=-840, z=120)
    front_r = s3d.at(s3d.material(s3d.box("crypt_front_right", 380, 220, 1600), *CONCRETE), x=590, y=-840, z=120)
    front_top = s3d.at(s3d.material(s3d.box("crypt_front_lintel", 800, 220, 1180), *CONCRETE), y=-840, z=540)
    parts.extend([wall_l, wall_r, wall_b, front_l, front_r, front_top])

    # Twin corner pilasters
    for sx in (-1, 1):
        pilaster = s3d.at(s3d.material(s3d.box(f"crypt_pilaster_{sx}", 180, 180, 1600), *CONCRETE), x=sx * 710, y=-860, z=120)
        parts.append(pilaster)

    # Pitched gable roof (z=1720..2150) + ridge finial
    roof_l = s3d.at(s3d.material(s3d.box("crypt_roof_slope_l", 880, 1940, 60), *SLATE), x=-400, z=1830, ry=-28)
    roof_r = s3d.at(s3d.material(s3d.box("crypt_roof_slope_r", 880, 1940, 60), *SLATE), x=400, z=1830, ry=28)
    finial = s3d.at(s3d.material(s3d.box("crypt_ridge_finial", 80, 240, 80), *CONCRETE), z=2070)
    parts.extend([roof_l, roof_r, finial])

    # Hinged barred iron door
    door_panel = s3d.at(s3d.material(s3d.box("crypt_door_panel", 780, 40, 400), *STEEL), y=-840, z=120)
    bars = []
    for bx in (-280, -140, 0, 140, 280):
        bar = s3d.at(s3d.material(s3d.box(f"crypt_door_bar_{bx}", 30, 30, 420), *STEEL), x=bx, y=-840, z=520)
        bars.append(bar)
    door_grp = s3d.group("crypt_door_group", door_panel, *bars)
    s3d.joint("crypt_door_hinge", door_grp, on=s3d.bbox(front_l, "+X-Y-Z"), kind="revolute", axis="Z", range=(0, 100))
    parts.append(door_grp)

    return s3d.assembly("sd_crypt_mausoleum_gabled_stone_mini", *parts)
