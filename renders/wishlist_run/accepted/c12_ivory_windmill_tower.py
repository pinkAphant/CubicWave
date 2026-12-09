"""Rust C12 ivory skin windmill tower seated at z=0: aged ivory (#e8e0cf) and walnut (#4e3222) lattice wind turbine tower with generator nacelle and three-blade rotor hub. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

IVORY = ("painted_metal", "#E8E0CF")
WALNUT = ("walnut", "#4E3222")
STEEL = ("steel", "#383D42")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tower_base", 1400, 120), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("tower_mast", 620, 1780, d2=260), *IVORY), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("nacelle", 320, 520), *WALNUT), y=120, z=1920, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("rotor_hub", 220, 180), *STEEL), y=-180, z=1920, rx=90))
        for i in range(3):
            parts.append(s3d.at(s3d.material(s3d.box(f"blade_{i}", 140, 30, 760), *IVORY), y=-260, z=1920, ry=i * 120))
    return s3d.assembly("c12_ivory_windmill_tower", *parts)
