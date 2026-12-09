"""Rust C12 rustbelt skin windmill tower seated at z=0: flaking oxide (#8b3a2b) and galvanized steel (#9aa2a8) lattice wind turbine tower with generator nacelle and three-blade rotor hub. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

OXIDE = ("painted_metal", "#8B3A2B")
GALV = ("brushed_steel", "#9AA2A8")
DARK = ("steel", "#3A3E42")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_ring", 1400, 120), *OXIDE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tower_mast", 260, 1900), *GALV), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("nacelle", 340, 520), *OXIDE), y=120, z=2060, rx=90))
        parts.append(s3d.at(s3d.material(s3d.sphere("rotor_hub", 220), *DARK), y=-420, z=2060))
        for i in range(3):
            parts.append(s3d.at(s3d.material(s3d.box(f"blade_{i}", 120, 24, 620), *GALV), y=-420, z=2160, ry=i * 120))
    return s3d.assembly("c12_rustbelt_windmill_tower", *parts)
