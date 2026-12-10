"""Rooftop industrial military_od HVAC chiller with twin fan shrouds."""
import sand3d as s3d

OLIVE = ("painted_metal", "#4E5D3C")
GUNMETAL = ("painted_metal", "#3A3F45")
STEEL = ("steel", "#2E3238")


def build():
    parts = []
    # Skid base frame at z=0
    for sx in (-480, 480):
        for sy in (-720, 720):
            parts.append(s3d.at(s3d.material(s3d.box(f"skid_{sx}_{sy}", 90, 90, 120), *STEEL), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("skid_deck", 1150, 1800, 60), *STEEL), z=120))

    # Main olive drab chiller housing (z=180..1280)
    parts.append(s3d.at(s3d.material(s3d.box("chiller_body", 1080, 1720, 1100), *OLIVE), z=180))

    # Gunmetal top cap & service panel
    parts.append(s3d.at(s3d.material(s3d.box("top_cap", 1120, 1760, 60), *GUNMETAL), z=1280))
    parts.append(s3d.at(s3d.material(s3d.box("ctrl_panel", 240, 40, 420), *GUNMETAL), x=-320, y=-880, z=420))

    # Twin top fan shrouds + 8-facet fan blades
    with s3d.facets(8):
        for fy in (-440, 440):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"fan_shroud_{fy}", 560, 140), *GUNMETAL), y=fy, z=1340))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"fan_hub_{fy}", 140, 80), *STEEL), y=fy, z=1480))
            for ang in (0, 90):
                parts.append(s3d.at(s3d.material(s3d.box(f"fan_blade_{fy}_{ang}", 480, 44, 20), *STEEL), y=fy, z=1520, rz=ang))

    # Side louvered coil grilles
    for sx in (-550, 550):
        for lz in (360, 560, 760, 960):
            parts.append(s3d.at(s3d.material(s3d.box(f"louver_{sx}_{lz}", 24, 1400, 40), *GUNMETAL), x=sx, z=lz))

    return s3d.assembly("roof_mil_hvac_chiller", *parts)
