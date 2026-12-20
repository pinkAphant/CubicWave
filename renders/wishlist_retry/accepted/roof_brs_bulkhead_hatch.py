"""Rooftop industrial brass_heritage bulkhead hatch seated at z=0: aged brass (#b88f38) and cast iron (#2b2d30) sloped rooftop stair bulkhead housing with real steel access door. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

BRASS = ("brass", "#b88f38")
IRON = ("steel", "#2b2d30")
GLASS = ("glass", "#86b8cf")


def build():
    parts = []
    # Sloped rooftop bulkhead housing (1300 x 1450 x 1600)
    parts.append(s3d.material(s3d.box("bulkhead_base", 1300, 1450, 140), *IRON))
    parts.append(s3d.at(s3d.material(s3d.box("bulkhead_wall_l", 120, 1450, 1260), *BRASS), x=-590, z=140))
    parts.append(s3d.at(s3d.material(s3d.box("bulkhead_wall_r", 120, 1450, 1260), *BRASS), x=590, z=140))
    parts.append(s3d.at(s3d.material(s3d.box("bulkhead_wall_b", 1060, 120, 1260), *BRASS), y=665, z=140))
    parts.append(s3d.at(s3d.material(s3d.box("access_door", 960, 60, 1200), *IRON), y=-695, z=140))
    parts.append(s3d.at(s3d.material(s3d.box("door_handle", 40, 40, 140), *BRASS), x=360, y=-735, z=720))
    parts.append(s3d.at(s3d.material(s3d.wedge("bulkhead_hood", 1300, 1450, 200, top=400), *IRON), z=1400))
    return s3d.assembly("roof_brs_bulkhead_hatch", *parts)
