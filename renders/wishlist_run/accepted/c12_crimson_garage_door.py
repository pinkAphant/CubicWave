"""Rust C12 crimson skin garage door seated at z=0: crimson (#9e1b24) and weathered brass (#c59b27) sectional roll-up garage door with horizontal ribs and side tracks. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

CRIMSON = ("painted_metal", "#9E1B24")
BRASS = ("brass", "#C59B27")
STEEL = ("steel", "#363A40")


def build():
    parts = []
    for sx in (-1040, 1040):
        parts.append(s3d.at(s3d.material(s3d.box(f"track_{sx}", 120, 180, 2400), *STEEL), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("door_panel", 1960, 100, 2200), *CRIMSON), z=0))
    for rz in (300, 800, 1300, 1800):
        parts.append(s3d.at(s3d.material(s3d.box(f"rib_{rz}", 1960, 30, 60), *BRASS), y=-65, z=rz))
    parts.append(s3d.at(s3d.material(s3d.box("handle", 200, 40, 40), *BRASS), y=-70, z=1000))
    return s3d.assembly("c12_crimson_garage_door", *parts)
