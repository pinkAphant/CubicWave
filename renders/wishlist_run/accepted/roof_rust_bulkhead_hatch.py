"""Rooftop industrial rusted_ind bulkhead hatch seated at z=0: weathered rust (#8a432b) and slate gray (#4f565e) sloped rooftop stair bulkhead housing with real steel access door. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

RUST = ("steel", "#8A432B")
SLATE = ("steel", "#4F565E")
DARK = ("steel", "#26282C")


def build():
    parts = []
    # Hollowed bulkhead housing (1300 x 1450 x 1600)
    outer = s3d.at(s3d.material(s3d.box("bulkhead_outer", 1300, 1450, 1600), *SLATE), z=0)
    inner_cut = s3d.at(s3d.box("bulkhead_void", 1140, 1290, 1440), z=0)
    parts.append(s3d.cut(outer, inner_cut))

    # Sloped rusted roof cap + access hatch door
    parts.append(s3d.at(s3d.material(s3d.box("rust_roof_cap", 1340, 1490, 90), *RUST), z=1510))
    parts.append(s3d.at(s3d.material(s3d.box("access_door", 760, 44, 1320), *RUST), x=0, y=-715, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("door_handle", 36, 40, 120), *DARK), x=280, y=-745, z=960))
    parts.append(s3d.at(s3d.material(s3d.box("top_vent", 420, 420, 120), *DARK), x=0, y=0, z=1600))
    return s3d.assembly("roof_rust_bulkhead_hatch", *parts)
