"""Rooftop industrial neon_cyber maintenance shed seated at z=0: dark charcoal (#1e2026) and amber warning (#ff7b00) compact rooftop elevator-machine penthouse shed with louvered vent and door. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

CHARCOAL = ("painted_metal", "#1E2026")
AMBER = ("painted_metal", "#FF7B00")
STEEL = ("steel", "#2A2E35")


def build():
    parts = []
    # Compact rooftop elevator-machine penthouse shed (1500 x 1900 x 2100)
    parts.append(s3d.material(s3d.box("shed_floor", 1500, 1900, 80), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.box("wall_back", 1500, 80, 1920), *CHARCOAL), y=910, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("wall_left", 80, 1740, 1920), *CHARCOAL), x=-710, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("wall_right", 80, 1740, 1920), *CHARCOAL), x=710, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("wall_front_l", 520, 80, 1920), *CHARCOAL), x=-490, y=-910, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("wall_front_r", 520, 80, 1920), *CHARCOAL), x=490, y=-910, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("door_lintel", 460, 80, 320), *CHARCOAL), y=-910, z=1680))
    parts.append(s3d.at(s3d.material(s3d.box("shed_door", 440, 40, 1600), *AMBER), y=-910, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("roof_slab", 1500, 1900, 100), *CHARCOAL), z=2000))
    parts.append(s3d.at(s3d.material(s3d.box("vent_box", 420, 420, 260), *AMBER), x=380, y=420, z=2100))
    return s3d.assembly("roof_cyb_maintenance_shed", *parts)
