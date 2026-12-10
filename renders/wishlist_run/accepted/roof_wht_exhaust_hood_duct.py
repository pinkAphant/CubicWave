"""Rooftop industrial clean_white exhaust hood duct seated at z=0: enamel white (#e6eaee) and sky blue (#4a90c2) commercial kitchen rooftop exhaust fan mushroom hood with elbow duct. Uses s3d.facets(8) for curved solids and keeps all parts grounded cleanly at z=0."""
import sand3d as s3d

WHITE = ("painted_metal", "#E6EAEE")
BLUE = ("painted_metal", "#4A90C2")
DARK = ("steel", "#363C42")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("curb_base", 420, 120), *DARK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("duct_pipe", 320, 960), *WHITE), z=120))
        parts.append(s3d.at(s3d.material(s3d.cone("mushroom_hood", 1100, 320, d2=260), *BLUE), z=1080))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hood_collar", 340, 120), *WHITE), z=1000))
    parts.append(s3d.at(s3d.material(s3d.box("elbow_duct", 360, 620, 360), *WHITE), y=440, z=620))
    parts.append(s3d.at(s3d.material(s3d.box("rain_cap", 420, 420, 40), *BLUE), y=740, z=980))
    return s3d.assembly("roof_wht_exhaust_hood_duct", *parts)
