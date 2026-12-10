"""Rooftop industrial brass_heritage maintenance shed seated at z=0: aged brass (#b88f38) and cast iron (#2b2d30) compact rooftop elevator-machine penthouse shed with louvered vent and door. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

BRASS = ("brass", "#B88F38")
IRON = ("steel", "#2B2D30")
DARK = ("steel", "#1E2024")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("shed_floor", 1500, 1900, 60), *IRON))
    parts.append(s3d.at(s3d.material(s3d.box("wall_back", 1500, 60, 1940), *BRASS), y=920, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("wall_left", 60, 1780, 1940), *BRASS), x=-720, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("wall_right", 60, 1780, 1940), *BRASS), x=720, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("wall_front_l", 520, 60, 1940), *BRASS), x=-490, y=-920, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("wall_front_r", 520, 60, 1940), *BRASS), x=490, y=-920, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("door_lintel", 460, 60, 340), *BRASS), y=-920, z=1660))
    parts.append(s3d.at(s3d.material(s3d.box("shed_door", 440, 40, 1600), *IRON), y=-920, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("vent_frame", 620, 80, 480), *IRON), x=720, z=1180))
    for i in range(4):
        parts.append(s3d.at(s3d.material(s3d.box(f"vent_louver_{i}", 560, 40, 40), *DARK), x=720, y=-20, z=1240 + i * 110))
    parts.append(s3d.at(s3d.material(s3d.box("roof_slab", 1560, 1960, 100), *IRON), z=2000))
    return s3d.assembly("roof_brs_maintenance_shed", *parts)
