"""Rooftop industrial clean_white maintenance shed seated at z=0: enamel white (#e6eaee) and sky blue (#4a90c2) compact rooftop elevator-machine penthouse shed with louvered vent and door. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

WHITE = ("painted_metal", "#E6EAEE")
BLUE = ("painted_metal", "#4A90C2")
DARK = ("steel", "#3A4048")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("shed_floor", 1500, 1900, 80), *DARK))
    parts.append(s3d.at(s3d.material(s3d.box("wall_back", 1500, 60, 1820), *WHITE), y=920, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("wall_left", 60, 1780, 1820), *WHITE), x=-720, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("wall_right", 60, 1780, 1820), *WHITE), x=720, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("wall_front_l", 520, 60, 1820), *WHITE), x=-490, y=-920, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("wall_front_r", 520, 60, 1820), *WHITE), x=490, y=-920, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("door_lintel", 460, 60, 220), *WHITE), y=-920, z=1680))
    parts.append(s3d.at(s3d.material(s3d.box("shed_door", 440, 40, 1600), *BLUE), y=-920, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("roof_slab", 1500, 1900, 200), *WHITE), z=1900))
    parts.append(s3d.at(s3d.material(s3d.box("roof_trim", 1500, 1900, 60), *BLUE), z=2040))
    return s3d.assembly("roof_wht_maintenance_shed", *parts)
