"""Rust C12 emerald skin windmill tower seated at z=0: deep emerald (#146b3a) and polished brass (#d4a843) lattice wind turbine tower with generator nacelle and three-blade rotor hub. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

EMERALD = ("painted_metal", "#146B3A")
BRASS = ("brass", "#D4A843")
STEEL = ("steel", "#343A40")

BASE_W = 1400
TOWER_H = 2400


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tower_foot", 1400, 120), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("tower_cone", 1100, 1900, d2=420), *EMERALD), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("nacelle", 420, 520), *BRASS), y=120, z=2020, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("rotor_hub", 220, 180), *BRASS), y=-320, z=2020, rx=90))
        for i in range(3):
            parts.append(s3d.at(s3d.material(s3d.box(f"blade_{i}", 160, 30, 760), *EMERALD), y=-400, z=2020, ry=i * 120))
    return s3d.assembly("c12_emerald_windmill_tower", *parts)
