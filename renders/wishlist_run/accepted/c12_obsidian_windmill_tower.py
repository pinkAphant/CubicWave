"""Rust C12 obsidian skin windmill tower seated at z=0: volcanic obsidian (#16161a) and molten orange (#ff5a1f) lattice wind turbine tower with generator nacelle and three-blade rotor hub. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

OBSIDIAN = ("rock", "#16161A")
MOLTEN = ("light", "#FF5A1F")
STEEL = ("steel", "#2E3238")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tower_base", 1400, 120), *OBSIDIAN), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("tower_cone", 1100, 1800, d2=420), *OBSIDIAN), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("nacelle", 360, 520), *STEEL), y=120, z=2040, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("rotor_hub", 220, 180), *MOLTEN), y=-260, z=2040, rx=90))
    for i, ang in enumerate((0, 120, 240)):
        parts.append(s3d.at(s3d.material(s3d.box(f"blade_{i}", 140, 30, 620), *MOLTEN), y=-320, z=2040, ry=ang))
    return s3d.assembly("c12_obsidian_windmill_tower", *parts)
