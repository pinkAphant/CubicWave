"""Industrial gray and safety-yellow rooftop elevator-machine penthouse shed."""
import sand3d as s3d

GRAY = ("painted_metal", "#727880")
YELLOW = ("painted_metal", "#E5B822")
DARK = ("steel", "#2A2E34")


def build():
    parts = []
    # Compact rooftop elevator-machine penthouse shed (1500 x 1900 x 2100)
    parts.append(s3d.at(s3d.material(s3d.box("shed_floor", 1500, 1900, 80), *GRAY), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("shed_wall_back", 1500, 60, 1920), *GRAY), y=920, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("shed_wall_left", 60, 1780, 1920), *GRAY), x=-720, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("shed_wall_right", 60, 1780, 1920), *GRAY), x=720, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("shed_front_pier_l", 420, 60, 1920), *YELLOW), x=-540, y=-920, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("shed_front_pier_r", 420, 60, 1920), *YELLOW), x=540, y=-920, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("shed_front_lintel", 660, 60, 320), *YELLOW), y=-920, z=1680))
    parts.append(s3d.at(s3d.material(s3d.box("shed_roof", 1560, 1960, 100), *YELLOW), z=2000))

    # Louvered vent on right side
    for i in range(4):
        parts.append(s3d.at(s3d.material(s3d.box(f"vent_louver_{i}", 40, 520, 40), *DARK), x=740, z=1200 + i * 120))

    return s3d.assembly("roof_haz_maintenance_shed", *parts)
