"""Rooftop industrial clean_white bulkhead hatch seated at z=0: enamel white (#e6eaee) and sky blue (#4a90c2) sloped rooftop stair bulkhead housing with real steel access door. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

WHITE = ("painted_metal", "#E6EAEE")
BLUE = ("painted_metal", "#4A90C2")
STEEL = ("steel", "#3A4048")
CONCRETE = ("concrete", "#9AA0A6")


def build():
    parts = []
    # Concrete roof curb + white bulkhead base box
    parts.append(s3d.material(s3d.box("roof_curb", 1300, 1450, 120), *CONCRETE))
    parts.append(s3d.at(s3d.material(s3d.box("bulkhead_base", 1220, 1370, 1180), *WHITE), z=120))
    # Sky-blue sloped roof cap (wedge)
    cap = s3d.wedge("bulkhead_cap", 1300, 1450, 300, top=260)
    parts.append(s3d.at(s3d.material(cap, *BLUE), z=1300))
    # Steel access door + handle
    parts.append(s3d.at(s3d.material(s3d.box("access_door", 860, 40, 1780), *STEEL), y=-695, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("door_handle", 30, 60, 140), *BLUE), x=340, y=-725, z=1020))
    asm = s3d.assembly("roof_wht_bulkhead_hatch", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
