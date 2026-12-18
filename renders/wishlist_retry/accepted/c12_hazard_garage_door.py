"""Rust C12 hazmat skin garage door seated at z=0: yellow (#e5b822) and charcoal (#2a2d34) hazard-striped sectional roll-up garage door with horizontal ribs and side tracks. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

YELLOW = ("painted_metal", "#e5b822")
CHARCOAL = ("painted_metal", "#2a2d34")
STEEL = ("brushed_steel", "#7f8790")


def build():
    parts = []
    for sx in (-1040, 1040):
        parts.append(s3d.material(s3d.at(s3d.box(f"track_{sx}", 80, 180, 2200), x=sx, z=0), *STEEL))
    parts.append(s3d.material(s3d.at(s3d.box("door_panel", 2000, 60, 2120), y=20, z=0), *YELLOW))
    for z in (200, 600, 1000, 1400, 1800):
        parts.append(s3d.material(s3d.at(s3d.box(f"rib_{z}", 1960, 24, 60), y=-22, z=z), *CHARCOAL))
    for i, x in enumerate((-600, 0, 600)):
        parts.append(s3d.material(s3d.at(s3d.box(f"chevron_{i}", 260, 24, 260), x=x, y=-34, z=900, ry=45), *CHARCOAL))
    return s3d.assembly("c12_hazard_garage_door", *parts)
