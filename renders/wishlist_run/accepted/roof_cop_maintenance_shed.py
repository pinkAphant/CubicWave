"""Rooftop industrial copper_patina maintenance shed seated at z=0: verdigris copper (#499b88) and bronze (#7a5430) compact rooftop elevator-machine penthouse shed with louvered vent and door. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

COPPER = ("copper", "#499B88")
BRONZE = ("copper", "#7A5430")
DARK = ("steel", "#2B2E33")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("shed_floor", 1500, 1900, 80), *BRONZE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("shed_wall_l", 60, 1900, 1920), *COPPER), x=-720, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("shed_wall_r", 60, 1900, 1920), *COPPER), x=720, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("shed_wall_b", 1380, 60, 1920), *COPPER), y=920, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("shed_door", 760, 44, 1720), *DARK), y=-926, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("shed_roof", 1500, 1900, 100), *BRONZE), z=2000))
    return s3d.assembly("roof_cop_maintenance_shed", *parts)
