"""Rust C12 scrap skin garage door seated at z=0: rusted sheet-metal (#7a4326) and welded rebar (#3d3f42) sectional roll-up garage door with horizontal ribs and side tracks. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

RUST = ("steel", "#7a4326")
REBAR = ("steel", "#3d3f42")
DARK = ("painted_metal", "#2b2d30")


def build():
    parts = []
    for sx in (-1040, 1040):
        parts.append(s3d.at(s3d.material(s3d.box(f"track_{sx}", 120, 180, 2400), *REBAR), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("door_panel", 1960, 60, 2200), *RUST), y=30, z=0))
    for rz in (300, 800, 1300, 1800):
        parts.append(s3d.at(s3d.material(s3d.box(f"rib_{rz}", 1960, 40, 60), *REBAR), y=-20, z=rz))
    parts.append(s3d.at(s3d.material(s3d.box("header", 2200, 120, 120), *DARK), y=30, z=2280))
    return s3d.assembly("c12_scrap_garage_door", *parts)
