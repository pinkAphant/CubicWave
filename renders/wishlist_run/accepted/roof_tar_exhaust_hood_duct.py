"""Rooftop industrial concrete_tar exhaust hood duct seated at z=0: tarred concrete (#525457) and galvanized trim (#a8b0b6) commercial kitchen rooftop exhaust fan mushroom hood with elbow duct. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

TAR = ("concrete", "#525457")
GALV = ("brushed_steel", "#a8b0b6")
DARK = ("steel", "#2e3238")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("curb_base", 420, 180), *TAR))
        parts.append(s3d.at(s3d.material(s3d.cylinder("fan_housing", 380, 320), *GALV), z=180))
        parts.append(s3d.at(s3d.material(s3d.cone("mushroom_hood", 420, 260, d2=1100), *TAR), z=500))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hood_cap", 1100, 40), *GALV), z=760))
        parts.append(s3d.at(s3d.material(s3d.cylinder("exhaust_stack", 320, 600), *GALV), z=800))
        parts.append(s3d.at(s3d.material(s3d.cylinder("rain_cap", 460, 40), *DARK), z=1360))
    return s3d.assembly("roof_tar_exhaust_hood_duct", *parts)
