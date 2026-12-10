"""Rooftop industrial military_od maintenance shed seated at z=0: olive drab (#4e5d3c) and gunmetal (#3a3f45) compact rooftop elevator-machine penthouse shed with louvered vent and door. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

OLIVE = ("painted_metal", "#4E5D3C")
GUNMETAL = ("steel", "#3A3F45")
DARK = ("painted_metal", "#262A2E")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("shed_floor", 1500, 1900, 80), *GUNMETAL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("shed_wall_l", 60, 1900, 1920), *OLIVE), x=-720, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("shed_wall_r", 60, 1900, 1920), *OLIVE), x=720, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("shed_wall_b", 1380, 60, 1920), *OLIVE), y=920, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("shed_wall_f", 1380, 60, 1920), *OLIVE), y=-920, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("shed_door", 760, 40, 1680), *DARK), y=-940, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("shed_roof", 1500, 1900, 100), *GUNMETAL), z=2000))
    parts.append(s3d.at(s3d.material(s3d.box("roof_vent", 420, 420, 180), *DARK), x=380, y=320, z=2100))
    return s3d.assembly("roof_mil_maintenance_shed", *parts)
