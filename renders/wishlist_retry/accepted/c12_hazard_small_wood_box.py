"""Rust C12 hazmat skin small wood box seated at z=0: yellow (#e5b822) and charcoal (#2a2d34) hazard-striped compact stash crate with hinged lid, padlock hasp, and slatted sides. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

YELLOW = ("painted_metal", "#E5B822")
CHARCOAL = ("painted_metal", "#2A2D34")
STEEL = ("brushed_steel", "#AEB5BD")
LOCK = ("steel", "#34383F")


def build():
    parts = []
    # Compact crate body with slatted sides and a hinged lid.
    parts.append(s3d.material(s3d.box("crate_floor", 550, 380, 30), *CHARCOAL))
    for x in (-260, 260):
        parts.append(s3d.at(s3d.material(s3d.box(f"crate_side_{x}", 30, 380, 300), *YELLOW), x=x, z=30))
    for y in (-175, 175):
        parts.append(s3d.at(s3d.material(s3d.box(f"crate_front_{y}", 490, 30, 300), *YELLOW), y=y, z=30))
    parts.append(s3d.at(s3d.material(s3d.box("crate_lid", 550, 380, 30), *CHARCOAL), z=330))
    for x in (-270, 270):
        parts.append(s3d.at(s3d.material(s3d.box(f"lid_rim_front_{x}", 20, 30, 20), *YELLOW), x=x, y=-180, z=320))
        parts.append(s3d.at(s3d.material(s3d.box(f"lid_rim_back_{x}", 20, 30, 20), *YELLOW), x=x, y=180, z=320))
    parts.append(s3d.at(s3d.material(s3d.box("padlock_hasp", 60, 20, 80), *LOCK), y=-200, z=270))
    return s3d.assembly("c12_hazard_small_wood_box", *parts)
