"""Rooftop industrial concrete_tar exhaust hood duct seated at z=0: tarred concrete (#525457) and galvanized trim (#a8b0b6) commercial kitchen rooftop exhaust fan mushroom hood with elbow duct. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

TAR = ("concrete", "#525457")
GALV = ("brushed_steel", "#a8b0b6")
DARK = ("steel", "#2e3238")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("curb_base", 420, 180), *TAR), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("fan_housing", 360, 320), *GALV), z=180))
        parts.append(s3d.at(s3d.material(s3d.cone("mushroom_hood", 360, 340, d2=1100), *GALV), z=500))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hood_cap", 1100, 60), *TAR), z=840))
        parts.append(s3d.at(s3d.material(s3d.cylinder("exhaust_stack", 320, 500), *TAR), x=420, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stack_cap", 420, 60), *GALV), x=420, z=500))
    return s3d.assembly("roof_tar_exhaust_hood_duct", *parts)
