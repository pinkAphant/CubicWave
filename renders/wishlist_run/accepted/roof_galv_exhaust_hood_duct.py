"""Rooftop industrial galvanized exhaust hood duct seated at z=0: galvanized sheet steel (#9aa2a8) and dark iron (#363a40) commercial kitchen rooftop exhaust fan mushroom hood with elbow duct. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

GALV = ("brushed_steel", "#9AA2A8")
IRON = ("steel", "#363A40")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("curb", 420, 120), *IRON), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("duct_pipe", 340, 1080), *GALV), z=120))
        parts.append(s3d.at(s3d.material(s3d.cone("mushroom_hood", 1100, 200, d2=360), *GALV), z=1200))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hood_cap", 380, 80), *IRON), z=1320))
    return s3d.assembly("roof_galv_exhaust_hood_duct", *parts)
