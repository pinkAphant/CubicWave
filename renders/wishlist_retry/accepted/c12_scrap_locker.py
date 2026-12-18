"""Rust C12 scrap skin locker seated at z=0: rusted sheet-metal (#7a4326) and welded rebar (#3d3f42) triple-bay metal gear locker with louvered vents and padlock clasps. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

RUST = ("steel", "#7A4326")
REBAR = ("steel", "#3D3F42")
LOCK = ("brass", "#B89038")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("locker_body", 500, 1100, 1950), *RUST), z=0))
    for i, dy in enumerate((-360, 0, 360)):
        parts.append(s3d.at(s3d.material(s3d.box(f"locker_door_{i}", 20, 320, 1800), *REBAR), x=255, y=dy, z=80))
        for j in range(4):
            parts.append(s3d.at(s3d.material(s3d.box(f"louver_{i}_{j}", 16, 220, 24), *REBAR), x=262, y=dy, z=1350 + j * 60))
        parts.append(s3d.at(s3d.material(s3d.box(f"clasp_{i}", 24, 60, 120), *LOCK), x=268, y=dy - 100, z=900))
    return s3d.assembly("c12_scrap_locker", *parts)
