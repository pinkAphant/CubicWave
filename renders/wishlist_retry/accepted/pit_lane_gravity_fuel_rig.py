"""Overhead gravity-feed pit refueling tower with hanging dry-break hose."""
import sand3d as s3d

STEEL = ("steel", "#2C3034")
ALUM = ("aluminium", "#C4CCD2")
RUBBER = ("rubber", "#1E2024")
RED = ("painted_metal", "#B83228")

WIDTH = 1140
DEPTH = 1140
HEIGHT = 2680


def build():
    parts = []
    # Four-leg steel tower (1140 x 1140 footprint, legs inset 20 mm from edges)
    for lx in (-550, 550):
        for ly in (-550, 550):
            parts.append(s3d.at(s3d.material(s3d.box(f"tower_leg_{lx}_{ly}", 40, 40, HEIGHT), *STEEL), x=lx, y=ly, z=0))

    # Cross beams
    parts.append(s3d.at(s3d.material(s3d.box("beam_front", 1060, 40, 40), *STEEL), y=-550, z=2180))
    parts.append(s3d.at(s3d.material(s3d.box("beam_back", 1060, 40, 40), *STEEL), y=550, z=2180))
    parts.append(s3d.at(s3d.material(s3d.box("beam_left", 40, 1060, 40), *STEEL), x=-550, z=2180))
    parts.append(s3d.at(s3d.material(s3d.box("beam_right", 40, 1060, 40), *STEEL), x=550, z=2180))

    # Elevated aluminium fuel tank (1060 x 1060 x 420 at z=2220..2640)
    tank = s3d.at(s3d.material(s3d.box("fuel_tank", 1060, 1060, 420), *ALUM), z=2220)
    parts.append(tank)

    # Red tank cap on top (z=2640..2680)
    with s3d.facets(8):
        cap = s3d.at(s3d.material(s3d.cylinder("tank_cap", 120, 40), *RED), x=0, y=0, z=2640)
        parts.append(cap)

    # Hanging rubber dry-break hose from tank bottom (z=2220) down to z=1200
    with s3d.facets(8):
        hose = s3d.at(s3d.material(s3d.cylinder("hose_drop", 48, 1020), *RUBBER), x=0, y=0, z=1200)
        nozzle = s3d.at(s3d.material(s3d.cylinder("dry_break_nozzle", 72, 120), *RED), x=0, y=0, z=1080)
        parts.extend([hose, nozzle])

    return s3d.assembly("pit_lane_gravity_fuel_rig", *parts)
