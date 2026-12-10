"""Rooftop industrial military_od bulkhead hatch seated at z=0: olive drab (#4e5d3c) and gunmetal (#3a3f45) sloped rooftop stair bulkhead housing with real steel access door. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

OD = ("painted_metal", "#4E5D3C")
GUN = ("painted_metal", "#3A3F45")
STEEL = ("steel", "#586068")
RUST = ("painted_metal", "#704228")


def build():
    parts = []
    # Base curb frame at z=0
    parts.append(s3d.at(s3d.material(s3d.box("curb_f", 1300, 80, 120), *GUN), y=-685, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("curb_b", 1300, 80, 120), *GUN), y=685, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("curb_l", 80, 1290, 120), *GUN), x=-610, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("curb_r", 80, 1290, 120), *GUN), x=610, z=0))

    # Hollow sloped bulkhead housing (open front -Y)
    parts.append(s3d.at(s3d.material(s3d.box("wall_l", 80, 1450, 1480), *OD), x=-610, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("wall_r", 80, 1450, 1480), *OD), x=610, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("wall_b", 1140, 80, 1480), *OD), y=685, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("roof_slab", 1300, 1450, 80), *GUN), z=1520))

    # Steel access door + handle + rusted kickplate
    parts.append(s3d.at(s3d.material(s3d.box("door_panel", 760, 40, 1320), *STEEL), y=-685, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("kickplate", 760, 16, 260), *RUST), y=-710, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("handle", 30, 60, 140), *GUN), x=300, y=-720, z=760))

    return s3d.assembly("roof_mil_bulkhead_hatch", *parts)
