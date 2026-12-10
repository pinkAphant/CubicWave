"""Rooftop industrial copper_patina exhaust hood duct seated at z=0: verdigris copper (#499b88) and bronze (#7a5430) commercial kitchen rooftop exhaust fan mushroom hood with elbow duct. Uses s3d.facets(8) for curved solids and keeps all parts grounded cleanly at z=0."""
import sand3d as s3d

COPPER = ("copper", "#499B88")
BRONZE = ("copper", "#7A5430")
DARK = ("steel", "#2B2E33")


def build():
    parts = []
    with s3d.facets(8):
        curb = s3d.at(s3d.material(s3d.box("roof_curb", 1100, 1100, 120), *BRONZE), z=0)
        duct = s3d.at(s3d.material(s3d.cylinder("exhaust_duct", 420, 1080), *COPPER), z=120)
        hood = s3d.at(s3d.material(s3d.cone("mushroom_hood", 1300, 200, d2=420), *COPPER), z=1200)
        cap = s3d.at(s3d.material(s3d.cylinder("hood_cap", 480, 80), *BRONZE), z=1400)
        parts.extend([curb, duct, hood, cap])
    return s3d.assembly("roof_cop_exhaust_hood_duct", *parts)
