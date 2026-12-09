"""Rust C12 sandstorm skin windmill tower seated at z=0: desert tan and matte olive lattice wind turbine tower with generator nacelle and three-blade rotor hub."""
import sand3d as s3d

TAN = ("painted_metal", "#C8B08A")
OLIVE = ("painted_metal", "#555D42")
STEEL = ("steel", "#454A50")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tower_base", 1400, 120), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("tower_cone", 900, 1900, d2=320), *TAN), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("nacelle", 340, 520), *OLIVE), y=120, z=2060, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("rotor_hub", 220, 180), *STEEL), y=-380, z=2060, rx=90))
        for i in range(3):
            parts.append(s3d.at(s3d.material(s3d.box(f"blade_{i}", 120, 24, 620), *OLIVE), y=-470, z=2120, ry=i * 120))
    return s3d.assembly("c12_sandstorm_windmill_tower", *parts)
