"""Rooftop industrial neon_cyber bulkhead hatch seated at z=0: dark charcoal (#1e2026) and amber warning (#ff7b00) sloped rooftop stair bulkhead housing with real steel access door. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

CONCRETE = ("concrete", "#23262c")
STEEL = ("steel", "#383e48")
AMBER = ("painted_metal", "#ff7b00")
NEON = ("light", "#ff7b00")


def build():
    parts = []
    # Concrete rooftop plinth base (1300 x 1450 x 180)
    parts.append(s3d.at(s3d.material(s3d.box("plinth_base", 1300, 1450, 180), *CONCRETE), z=0))
    # Sloped steel bulkhead housing (z=180..1420)
    parts.append(s3d.at(s3d.material(s3d.box("bulkhead_back", 1180, 120, 1240), *STEEL), y=560, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("bulkhead_l", 120, 1200, 1240), *STEEL), x=-530, y=-60, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("bulkhead_r", 120, 1200, 1240), *STEEL), x=530, y=-60, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("bulkhead_roof", 1300, 1320, 180), *CONCRETE), y=-40, z=1420))
    # Amber hazard stripe band across front face
    parts.append(s3d.at(s3d.material(s3d.box("hazard_band", 1180, 30, 140), *AMBER), y=-660, z=1180))
    # Steel access door with glowing amber threshold strip
    parts.append(s3d.at(s3d.material(s3d.box("access_door", 820, 60, 1120), *STEEL), y=-620, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("door_glow_strip", 760, 20, 40), *NEON), y=-656, z=1240))
    return s3d.assembly("roof_cyb_bulkhead_hatch", *parts)
