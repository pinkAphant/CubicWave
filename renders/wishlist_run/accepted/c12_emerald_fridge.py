"""Rust C12 emerald skin fridge seated at z=0: deep emerald (#146b3a) and polished brass (#d4a843) armored industrial refrigerator with heavy latch handle, vents, and freezer door. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

EMERALD = ("painted_metal", "#146B3A")
BRASS = ("brass", "#D4A843")
STEEL = ("steel", "#3A4046")
DARK = ("painted_metal", "#1E2428")


def build():
    parts = []
    # Armored industrial refrigerator: 750 x 750 x 1850 mm
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 750, 750, 80), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("body", 750, 750, 1770), *EMERALD), z=80))
    # Front door (inset from body front) + brass latch handle + freezer door
    parts.append(s3d.at(s3d.material(s3d.box("door", 670, 30, 1100), *EMERALD), y=-360, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("freezer_door", 670, 30, 500), *EMERALD), y=-360, z=1260))
    parts.append(s3d.at(s3d.material(s3d.box("handle", 40, 60, 300), *BRASS), x=-260, y=-390, z=700))
    parts.append(s3d.at(s3d.material(s3d.box("freezer_handle", 40, 60, 200), *BRASS), x=-260, y=-390, z=1400))
    # Brass trim strips across door seams
    parts.append(s3d.at(s3d.material(s3d.box("trim_top", 750, 30, 40), *BRASS), y=-360, z=1780))
    parts.append(s3d.at(s3d.material(s3d.box("trim_mid", 750, 30, 40), *BRASS), y=-360, z=1220))
    # Side vent slats
    for i in range(4):
        parts.append(s3d.at(s3d.material(s3d.box(f"vent_{i}", 20, 500, 30), *DARK), x=370, z=300 + i * 90))
    return s3d.assembly("c12_emerald_fridge", *parts)
