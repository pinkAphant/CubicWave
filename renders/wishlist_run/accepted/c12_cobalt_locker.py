"""Rust C12 cobalt skin locker seated at z=0: cobalt blue (#1e4fa3) and brushed steel (#8a929a) triple-bay metal gear locker with louvered vents and padlock clasps. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

COBALT = ("painted_metal", "#1E4FA3")
STEEL = ("brushed_steel", "#8A929A")
DARK = ("steel", "#23282D")
LOCK = ("chrome", "#C8CDD2")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 500, 1100, 80), *DARK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("locker_body", 480, 1080, 1850), *COBALT), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("top_cap", 500, 1100, 20), *STEEL), z=1930))
    for i in range(3):
        yc = -350 + i * 350
        parts.append(s3d.at(s3d.material(s3d.box(f"door_{i}", 18, 320, 1720), *COBALT), x=249, y=yc, z=120))
        for j in range(4):
            parts.append(s3d.at(s3d.material(s3d.box(f"vent_{i}_{j}", 12, 220, 18), *DARK), x=258, y=yc, z=1500 + j * 45))
        parts.append(s3d.at(s3d.material(s3d.box(f"handle_{i}", 24, 24, 120), *LOCK), x=262, y=yc - 110, z=950))
        parts.append(s3d.at(s3d.material(s3d.box(f"clasp_{i}", 20, 40, 60), *LOCK), x=260, y=yc - 110, z=880))
    return s3d.assembly("c12_cobalt_locker", *parts)
