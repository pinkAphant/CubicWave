"""Rooftop industrial matte_black maintenance shed seated at z=0: matte black (#22252a) and brushed aluminum (#c4cbd1) compact rooftop elevator-machine penthouse shed with louvered vent and door. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

BLACK = ("painted_metal", "#22252A")
ALU = ("aluminium", "#C4CBD1")
DARK = ("steel", "#1B1E22")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("shed_floor", 1500, 1900, 80), *BLACK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("shed_wall_l", 60, 1900, 1920), *BLACK), x=-720, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("shed_wall_r", 60, 1900, 1920), *BLACK), x=720, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("shed_wall_b", 1380, 60, 1920), *BLACK), y=920, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("shed_wall_f", 1380, 60, 1920), *BLACK), y=-920, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("shed_roof", 1500, 1900, 100), *BLACK), z=2000))
    parts.append(s3d.at(s3d.material(s3d.box("shed_door", 760, 40, 1720), *ALU), y=-940, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("shed_vent", 420, 120, 320), *ALU), x=420, y=-960, z=1480))
    return s3d.assembly("roof_blk_maintenance_shed", *parts)
