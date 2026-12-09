"""Vertical totem truss with moving-head beam fixture."""
import sand3d as s3d

STEEL = ("steel", "#2C3036")
ALU = ("aluminium", "#C8D0D8")
BLACK = ("painted_metal", "#1E2024")
BEAM = ("light", "#48E8FF")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("weighted_baseplate", 650, 650, 60), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.box("truss_chord_1", 40, 40, 2200), *ALU), x=-110, y=-110, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("truss_chord_2", 40, 40, 2200), *ALU), x=-110, y=110, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("truss_chord_3", 40, 40, 2200), *ALU), x=110, y=-110, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("truss_chord_4", 40, 40, 2200), *ALU), x=110, y=110, z=60))
    for rz in (420, 820, 1220, 1620, 2020):
        parts.append(s3d.at(s3d.material(s3d.box(f"truss_lace_x_{rz}", 220, 24, 24), *ALU), z=rz))
        parts.append(s3d.at(s3d.material(s3d.box(f"truss_lace_y_{rz}", 24, 220, 24), *ALU), z=rz))
    parts.append(s3d.at(s3d.material(s3d.box("moving_head_yoke", 260, 180, 190), *BLACK), z=2260))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("moving_head_beam", 120, 160), *BEAM), x=-80, z=2350, ry=90))
    return s3d.assembly("ev_truss_rig_vertical_totem_truss", *parts)
