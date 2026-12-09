"""Rust C12 scrap skin locker seated at z=0: rusted sheet-metal (#7a4326) and welded rebar (#3d3f42) triple-bay metal gear locker with louvered vents and padlock clasps. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

RUST = ("steel", "#7A4326")
REBAR = ("steel", "#3D3F42")
LOCK = ("brass", "#C99A3B")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("locker_body", 500, 1100, 1950), *RUST), z=0))
    # welded rebar corner posts
    for sx in (-240, 240):
        for sy in (-540, 540):
            parts.append(s3d.at(s3d.material(s3d.box(f"rebar_post_{sx}_{sy}", 20, 20, 1950), *REBAR), x=sx, y=sy, z=0))
    # three door panels with louvered vents and padlock clasps
    for i in range(3):
        dz = 120 + i * 600
        parts.append(s3d.at(s3d.material(s3d.box(f"door_{i}", 20, 980, 520), *RUST), x=255, z=dz))
        for v in range(4):
            parts.append(s3d.at(s3d.material(s3d.box(f"louver_{i}_{v}", 12, 300, 20), *REBAR), x=262, z=dz + 300 + v * 45))
        parts.append(s3d.at(s3d.material(s3d.box(f"clasp_{i}", 16, 60, 90), *LOCK), x=266, z=dz + 240))
    return s3d.assembly("c12_scrap_locker", *parts)
