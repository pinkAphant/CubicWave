"""Rust C12 cobalt skin garage door seated at z=0: cobalt blue (#1e4fa3) and brushed steel (#8a929a) sectional roll-up garage door with horizontal ribs and side tracks. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

COBALT = ("painted_metal", "#1E4FA3")
STEEL = ("brushed_steel", "#8A929A")
DARK = ("painted_metal", "#23282D")


def build():
    parts = []
    for sx in (-1, 1):
        parts.append(s3d.material(s3d.at(s3d.box(f"track_{sx}", 180, 180, 2400), x=sx * 1010, z=0), *DARK))
    parts.append(s3d.material(s3d.at(s3d.box("door_panel", 1840, 120, 2240), z=0), *COBALT))
    for i in range(5):
        parts.append(s3d.material(s3d.at(s3d.box(f"rib_{i}", 1800, 160, 60), z=200 + i * 420), *STEEL))
    parts.append(s3d.material(s3d.at(s3d.box("handle", 200, 200, 60), y=-100, z=1100), *STEEL))
    return s3d.assembly("c12_cobalt_garage_door", *parts)
