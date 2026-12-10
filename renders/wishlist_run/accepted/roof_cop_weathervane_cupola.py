"""Rooftop industrial copper_patina weathervane cupola seated at z=0."""
import sand3d as s3d

COPPER = ("copper", "#499B88")
BRONZE = ("copper", "#7A5430")
DARK = ("steel", "#2B2E33")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("cupola_base", 900, 120), *BRONZE))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cupola_drum", 620, 680), *COPPER), z=120))
        parts.append(s3d.at(s3d.material(s3d.cone("cupola_roof", 760, 420, d2=60), *BRONZE), z=800))
        parts.append(s3d.at(s3d.material(s3d.cylinder("vane_mast", 44, 630), *DARK), z=1220))
    parts.append(s3d.at(s3d.material(s3d.box("vane_cross_ns", 420, 36, 36), *DARK), z=1520))
    parts.append(s3d.at(s3d.material(s3d.box("vane_cross_ew", 36, 420, 36), *DARK), z=1520))
    parts.append(s3d.at(s3d.material(s3d.box("vane_arrow", 680, 24, 120), *DARK), z=1730))
    return s3d.assembly("roof_cop_weathervane_cupola", *parts)
