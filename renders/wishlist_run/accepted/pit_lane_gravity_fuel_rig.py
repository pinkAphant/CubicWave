"""Overhead gravity-feed pit refueling tower with hanging dry-break hose."""
import sand3d as s3d

STEEL = ("steel", "#2C3034")
ALU = ("aluminium", "#C4CCD2")
RUBBER = ("rubber", "#1E2024")
RED = ("painted_metal", "#B83228")

W, D, H = 1140, 1140, 2680


def build():
    parts = []
    # Four-leg steel tower frame (1140 x 1140 footprint)
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"tower_leg_{sx}_{sy}", 64, 64, 2240), *STEEL), x=sx * 538, y=sy * 538, z=0))
    # Cross beams at z=2200..2260
    parts.append(s3d.at(s3d.material(s3d.box("beam_front", 1080, 56, 60), *STEEL), y=-538, z=2200))
    parts.append(s3d.at(s3d.material(s3d.box("beam_back", 1080, 56, 60), *STEEL), y=538, z=2200))
    parts.append(s3d.at(s3d.material(s3d.box("beam_left", 56, 1080, 60), *STEEL), x=-538, z=2200))
    parts.append(s3d.at(s3d.material(s3d.box("beam_right", 56, 1080, 60), *STEEL), x=538, z=2200))
    # Elevated aluminium fuel tank (z=2260..2620) + top cap (z=2620..2680)
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("fuel_tank", 320, 960), *ALU), x=-480, z=2440, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_cap", 120, 60), *RED), x=420, z=2440, ry=90))
        # Hanging rubber dry-break hose loop
        parts.append(s3d.at(s3d.material(s3d.torus("hose_loop", 260, 36), *RUBBER), x=220, y=-180, z=2120, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hose_nozzle", 48, 180), *RUBBER), x=220, y=-180, z=1940))
    return s3d.assembly("pit_lane_gravity_fuel_rig", *parts)
