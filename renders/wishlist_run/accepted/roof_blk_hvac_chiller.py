"""Rooftop industrial matte_black hvac chiller seated at z=0."""
import sand3d as s3d

BLACK = ("painted_metal", "#22252A")
ALU = ("aluminium", "#C4CBD1")
DARK = ("steel", "#1B1E22")


def build():
    parts = []
    # Skid base frame at z=0
    for sx in (-520, 520):
        for sy in (-820, 820):
            parts.append(s3d.at(s3d.material(s3d.box(f"skid_{sx}_{sy}", 110, 110, 120), *DARK), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("skid_deck", 1150, 1800, 60), *DARK), z=120))

    # Main chiller housing
    parts.append(s3d.at(s3d.material(s3d.box("chiller_body", 1080, 1720, 1180), *BLACK), z=180))
    # Brushed aluminum top cap
    parts.append(s3d.at(s3d.material(s3d.box("alu_cap", 1120, 1760, 60), *ALU), z=1360))

    # Twin fan shrouds on top
    with s3d.facets(8):
        for fx in (-260, 260):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"fan_shroud_{fx}", 460, 180), *ALU), x=fx, y=320, z=1420))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"fan_hub_{fx}", 120, 60), *DARK), x=fx, y=320, z=1600))

    # Louvered coil grilles on -Y face
    for i in range(6):
        parts.append(s3d.at(s3d.material(s3d.box(f"louver_{i}", 920, 30, 40), *ALU), y=-875, z=320 + i * 140))

    return s3d.assembly("roof_blk_hvac_chiller", *parts)
