"""Compact rooftop elevator-machine penthouse shed."""
import sand3d as s3d

WHITE = ("painted_metal", "#E6EAEE")
BLUE = ("painted_metal", "#4A90C2")
DARK = ("painted_metal", "#2A3038")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("floor_slab", 1500, 1900, 80), *DARK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("wall_back", 1500, 80, 1820), *WHITE), y=910, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("wall_left", 80, 1740, 1820), *WHITE), x=-710, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("wall_right", 80, 1740, 1820), *WHITE), x=710, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("wall_front_l", 500, 80, 1820), *WHITE), x=-500, y=-910, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("wall_front_r", 500, 80, 1820), *WHITE), x=500, y=-910, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("door_lintel", 500, 80, 200), *WHITE), y=-910, z=1700))
    parts.append(s3d.at(s3d.material(s3d.box("shed_door", 480, 40, 1600), *BLUE), y=-910, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("roof_deck", 1500, 1900, 80), *BLUE), z=1900))
    parts.append(s3d.at(s3d.material(s3d.box("roof_vent_box", 420, 420, 120), *DARK), x=320, y=320, z=1980))
    return s3d.assembly("roof_wht_maintenance_shed", *parts)
