"""Rooftop industrial hazard_hvac bulkhead hatch seated at z=0: industrial gray (#727880) and safety yellow (#e5b822) sloped rooftop stair bulkhead housing with real steel access door. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

GRAY = ("painted_metal", "#727880")
YELLOW = ("painted_metal", "#E5B822")
STEEL = ("steel", "#3A3F45")
DARK = ("painted_metal", "#23262A")


def build():
    parts = []
    # Base curb frame
    parts.append(s3d.material(s3d.box("bulkhead_curb", 1300, 1450, 120), *YELLOW))
    # Sloped rooftop stair bulkhead housing (120..1480)
    parts.append(s3d.at(s3d.material(s3d.box("bulkhead_body", 1220, 1370, 1360), *GRAY), z=120))
    # Front access door (front -Y)
    parts.append(s3d.at(s3d.material(s3d.box("access_door", 760, 36, 1220), *STEEL), y=-703, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("door_handle", 32, 48, 120), *YELLOW), x=280, y=-725, z=700))
    # Top weather hood (1480..1600)
    parts.append(s3d.at(s3d.material(s3d.box("top_hood", 1300, 1450, 120), *YELLOW), z=1480))
    return s3d.assembly("roof_haz_bulkhead_hatch", *parts)
