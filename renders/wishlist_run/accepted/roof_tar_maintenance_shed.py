"""Rooftop industrial concrete_tar maintenance shed seated at z=0: tarred concrete (#525457) and galvanized trim (#a8b0b6) compact rooftop elevator-machine penthouse shed with louvered vent and door. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

TAR = ("concrete", "#525457")
GALV = ("brushed_steel", "#A8B0B6")
DARK = ("steel", "#2E3238")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("shed_floor", 1500, 1900, 80), *TAR), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("back_wall", 1500, 80, 1920), *TAR), y=910, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("left_wall", 80, 1740, 1920), *TAR), x=-710, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("right_wall", 80, 1740, 1920), *TAR), x=710, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("front_pier_l", 420, 80, 1920), *TAR), x=-540, y=-910, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("front_pier_r", 420, 80, 1920), *TAR), x=540, y=-910, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("front_lintel", 660, 80, 220), *TAR), y=-910, z=1780))
    parts.append(s3d.at(s3d.material(s3d.box("shed_door", 640, 40, 1700), *GALV), y=-910, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("roof_slab", 1560, 1960, 100), *TAR), z=2000))
    parts.append(s3d.at(s3d.material(s3d.box("roof_curb", 1540, 1940, 60), *GALV), z=2040))
    # Side louvered vent
    parts.append(s3d.at(s3d.material(s3d.box("vent_frame", 40, 520, 420), *GALV), x=730, z=1200))
    for i in range(4):
        parts.append(s3d.at(s3d.material(s3d.box(f"louver_{i}", 50, 480, 30), *DARK), x=735, z=1260 + i * 90))
    asm = s3d.assembly("roof_tar_maintenance_shed", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
