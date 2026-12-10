"""Rooftop industrial hazard_hvac bulkhead hatch seated at z=0: industrial gray (#727880) and safety yellow (#e5b822) sloped rooftop stair bulkhead housing with real steel access door. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

GRAY = ("painted_metal", "#727880")
YELLOW = ("painted_metal", "#E5B822")
STEEL = ("steel", "#3A3F45")
DARK = ("painted_metal", "#23262A")


def build():
    parts = []
    # Base curb frame seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("bulkhead_curb", 1300, 1450, 120), *YELLOW), z=0))
    # Sloped rooftop stair bulkhead housing (z=120..1480)
    parts.append(s3d.at(s3d.material(s3d.box("bulkhead_wall_l", 120, 1450, 1360), *GRAY), x=-590, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("bulkhead_wall_r", 120, 1450, 1360), *GRAY), x=590, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("bulkhead_back", 1060, 120, 1360), *GRAY), y=665, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("bulkhead_front_l", 340, 120, 1360), *GRAY), x=-480, y=-665, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("bulkhead_front_r", 340, 120, 1360), *GRAY), x=480, y=-665, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("bulkhead_lintel", 580, 120, 260), *GRAY), y=-665, z=1220))
    # Sloped yellow roof cap
    parts.append(s3d.at(s3d.material(s3d.box("bulkhead_roof", 1300, 1450, 120), *YELLOW), z=1480))
    # Real steel access door + handle
    parts.append(s3d.at(s3d.material(s3d.box("access_door", 560, 44, 1100), *STEEL), y=-665, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("door_handle", 30, 60, 120), *DARK), x=220, y=-700, z=620))
    return s3d.assembly("roof_haz_bulkhead_hatch", *parts)
