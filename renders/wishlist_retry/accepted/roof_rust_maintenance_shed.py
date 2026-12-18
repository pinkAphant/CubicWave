"""Rooftop industrial rusted_ind maintenance shed seated at z=0."""
import sand3d as s3d

RUST = ("painted_metal", "#8A432B")
SLATE = ("painted_metal", "#4F565E")
DARK = ("steel", "#2B2E33")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("floor_deck", 1500, 1900, 80), *SLATE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("wall_back", 1500, 80, 1940), *RUST), y=910, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("wall_left", 80, 1740, 1940), *RUST), x=-710, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("wall_right", 80, 1740, 1940), *RUST), x=710, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("wall_front_l", 520, 80, 1940), *RUST), x=-490, y=-910, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("wall_front_r", 520, 80, 1940), *RUST), x=490, y=-910, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("door_lintel", 460, 80, 340), *RUST), y=-910, z=1680))
    parts.append(s3d.at(s3d.material(s3d.box("shed_roof", 1560, 1960, 80), *SLATE), z=2020))
    parts.append(s3d.at(s3d.material(s3d.box("roof_vent", 420, 420, 160), *DARK), y=200, z=2100))
    return s3d.assembly("roof_rust_maintenance_shed", *parts)
