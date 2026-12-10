"""Vice City C12 sunset_neon pool cabana seated at z=0: deep purple (#3c1e5c) with glowing magenta (#ff2e93) and cyan (#00f0ff) neon beachfront pool cabana pavilion with louvered sides and striped roof. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

PURPLE = ("painted_metal", "#3C1E5C")
MAGENTA = ("light", "#FF2E93")
CYAN = ("light", "#00F0FF")
CONCRETE = ("concrete", "#D8D4CC")
STEEL = ("steel", "#2A2E34")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 1800, 2200, 120), *CONCRETE), z=0))
    for sx in (-820, 820):
        for sy in (-1020, 1020):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 90, 90, 2080), *PURPLE), x=sx, y=sy, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("louver_back", 1640, 40, 1400), *PURPLE), y=1020, z=220))
    for i in range(6):
        parts.append(s3d.at(s3d.material(s3d.box(f"louver_slat_{i}", 1640, 30, 60), *PURPLE), y=1020, z=320 + i * 220))
    parts.append(s3d.at(s3d.material(s3d.box("neon_magenta_band", 1840, 2240, 60), *MAGENTA), z=2180))
    parts.append(s3d.at(s3d.material(s3d.box("neon_cyan_band", 1860, 2260, 40), *CYAN), z=2210))
    parts.append(s3d.at(s3d.material(s3d.box("roof_slab", 1800, 2200, 80), *PURPLE), z=2170))
    return s3d.assembly("vice_neon_pool_cabana", *parts)
