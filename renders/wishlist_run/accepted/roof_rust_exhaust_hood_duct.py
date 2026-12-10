"""Rooftop industrial rusted_ind exhaust hood duct seated at z=0: weathered rust (#8a432b) and slate gray (#4f565e) commercial kitchen rooftop exhaust fan mushroom hood with elbow duct. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

RUST = ("steel", "#8A432B")
SLATE = ("steel", "#4F565E")
DARK = ("steel", "#2B2E33")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("duct_pipe", 320, 1180), *SLATE), x=-320, z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("mushroom_hood", 340, 220, d2=1100), *RUST), x=-320, z=1180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hood_cap", 1100, 40), *DARK), x=-320, z=1360))
        parts.append(s3d.at(s3d.material(s3d.cylinder("elbow_duct", 320, 620), *SLATE), x=-320, y=0, z=620, ry=90))
    return s3d.assembly("roof_rust_exhaust_hood_duct", *parts)
