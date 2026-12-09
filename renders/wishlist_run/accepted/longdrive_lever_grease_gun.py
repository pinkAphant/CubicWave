"""Pistol-grip lever grease gun with chrome pump head and T-handle pull rod."""
import sand3d as s3d

BLUE = ("painted_metal", "#2E5896")
CHROME = ("chrome", "#CFD6DC")
BLACK = ("rubber", "#22252A")


def build():
    parts = []
    # Pistol grip seated at z=0
    grip = s3d.at(s3d.material(s3d.box("pistol_grip", 34, 42, 118), *BLUE), x=0, y=120, z=0)
    parts.append(grip)

    # Main blue steel barrel along Y (y=-120..+120)
    with s3d.facets(12):
        barrel = s3d.at(s3d.material(s3d.cylinder("grease_barrel", 48, 240), *BLUE), x=0, y=120, z=128, rx=90)
        parts.append(barrel)

    # Chrome pump head + lever + T-handle pull rod at front (y=-120)
    with s3d.facets(12):
        head = s3d.at(s3d.material(s3d.cylinder("chrome_pump_head", 56, 48), *CHROME), x=0, y=-110, z=128, rx=90)
        parts.append(head)

    # Flex hose coupler + nozzle
    with s3d.facets(8):
        coupler = s3d.at(s3d.material(s3d.cylinder("flex_coupler", 24, 56), *CHROME), x=0, y=-150, z=128, rx=90)
        parts.append(coupler)

    # T-handle pull rod at rear (y=+120..+210)
    with s3d.facets(8):
        pull_rod = s3d.at(s3d.material(s3d.cylinder("t_pull_rod", 14, 90), *CHROME), x=0, y=120, z=128, rx=-90)
        t_handle = s3d.at(s3d.material(s3d.cylinder("t_handle_grip", 22, 120), *BLACK), x=-60, y=200, z=128, ry=90)
        parts.extend([pull_rod, t_handle])

    # Pump lever on top
    lever = s3d.at(s3d.material(s3d.box("pump_lever", 16, 110, 12), *CHROME), x=0, y=-20, z=150)
    parts.append(lever)

    return s3d.assembly("longdrive_lever_grease_gun", *parts)
