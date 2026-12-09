"""Rust C12 crimson skin locker seated at z=0: crimson (#9e1b24) and weathered brass (#c59b27) triple-bay metal gear locker with louvered vents and padlock clasps. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

CRIMSON = ("painted_metal", "#9E1B24")
BRASS = ("brass", "#C59B27")
STEEL = ("steel", "#34383E")
DARK = ("painted_metal", "#24272B")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("locker_plinth", 500, 1100, 80), *DARK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("locker_body", 480, 1080, 1830), *CRIMSON), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("locker_top_trim", 500, 1100, 40), *BRASS), z=1910))
    for i, dy in enumerate((-350, 0, 350)):
        parts.append(s3d.at(s3d.material(s3d.box(f"locker_door_{i}", 24, 320, 1720), *CRIMSON), x=246, y=dy, z=120))
        parts.append(s3d.at(s3d.material(s3d.box(f"locker_vent_{i}", 16, 220, 120), *DARK), x=254, y=dy, z=1580))
        parts.append(s3d.at(s3d.material(s3d.box(f"locker_clasp_{i}", 20, 40, 80), *BRASS), x=258, y=dy - 110, z=920))
    return s3d.assembly("c12_crimson_locker", *parts)
