"""Rooftop industrial hazard_hvac maintenance shed seated at z=0: industrial gray (#727880) and safety yellow (#e5b822) compact rooftop elevator-machine penthouse shed with louvered vent and door. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

GRAY = ("painted_metal", "#727880")
YELLOW = ("painted_metal", "#E5B822")
DARK = ("steel", "#2A2E34")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("shed_floor", 1500, 1900, 80), *DARK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("shed_back", 1500, 80, 1920), *GRAY), y=910, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("shed_left", 80, 1740, 1920), *GRAY), x=-710, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("shed_right", 80, 1740, 1920), *GRAY), x=710, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("front_pier_l", 420, 80, 1920), *GRAY), x=-540, y=-910, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("front_pier_r", 420, 80, 1920), *GRAY), x=540, y=-910, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("front_lintel", 660, 80, 220), *YELLOW), y=-910, z=1780))
    parts.append(s3d.at(s3d.material(s3d.box("shed_roof", 1560, 1960, 100), *YELLOW), z=2000))
    # side louvered vent slats
    for i in range(4):
        parts.append(s3d.at(s3d.material(s3d.box(f"louver_{i}", 40, 620, 60), *DARK), x=730, z=1100 + i * 140))
    return s3d.assembly("roof_haz_maintenance_shed", *parts)
