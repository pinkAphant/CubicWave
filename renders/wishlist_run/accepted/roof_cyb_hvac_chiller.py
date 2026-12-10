"""Rooftop industrial neon_cyber hvac chiller seated at z=0."""
import sand3d as s3d

DARK = ("painted_metal", "#1E2026")
AMBER = ("painted_metal", "#FF7B00")
STEEL = ("steel", "#2A2E35")
FAN_DARK = ("painted_metal", "#14161A")


def build():
    parts = []
    # Skid base frame at z=0
    skid = s3d.at(s3d.material(s3d.box("chiller_skid_base", 1150, 1800, 80), *STEEL), z=0)
    parts.append(skid)

    # Main chiller housing
    housing = s3d.at(s3d.material(s3d.box("chiller_housing", 1100, 1720, 620), *DARK), z=80)
    parts.append(housing)

    # Amber warning stripe band
    stripe = s3d.at(s3d.material(s3d.box("chiller_amber_band", 1120, 1740, 60), *AMBER), z=320)
    parts.append(stripe)

    # Twin top fan shrouds + fan blades
    with s3d.facets(8):
        for idx, fy in enumerate((-420, 420)):
            shroud = s3d.at(
                s3d.material(s3d.cylinder(f"fan_shroud_{idx}", 480, 120), *AMBER),
                x=0,
                y=fy,
                z=700,
            )
            hub = s3d.at(
                s3d.material(s3d.cylinder(f"fan_hub_{idx}", 120, 140), *FAN_DARK),
                x=0,
                y=fy,
                z=700,
            )
            parts.extend([shroud, hub])

    # Side louvered coil grilles
    for idx, sx in enumerate((-560, 560)):
        louver = s3d.at(
            s3d.material(s3d.box(f"coil_louver_{idx}", 30, 1400, 420), *AMBER),
            x=sx,
            y=0,
            z=140,
        )
        parts.append(louver)

    return s3d.assembly("roof_cyb_hvac_chiller", *parts)
