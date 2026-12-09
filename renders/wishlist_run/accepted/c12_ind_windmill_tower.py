"""Rust C12 industrial skin windmill tower seated at z=0."""
import sand3d as s3d

ORANGE = ("painted_metal", "#F06418")
SLATE = ("painted_metal", "#2F353B")
STEEL = ("steel", "#5C646C")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_ring", 1400, 120), *SLATE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tower_base", 420, 1400), *ORANGE), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tower_mid", 300, 600), *SLATE), z=1520))
        parts.append(s3d.at(s3d.material(s3d.cylinder("nacelle", 340, 620), *ORANGE), z=2060, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("rotor_hub", 220, 180), *STEEL), x=-700, z=2180, ry=90))
        for i, ang in enumerate((0, 120, 240)):
            parts.append(s3d.at(s3d.material(s3d.box(f"blade_{i}", 40, 120, 620), *ORANGE), x=-720, z=2180, ry=ang))
    return s3d.assembly("c12_ind_windmill_tower", *parts)
