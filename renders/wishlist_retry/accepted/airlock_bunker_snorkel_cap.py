"""580x580x1350 mm surface-protruding mushroom bunker air-intake snorkel seated at z=0."""
import sand3d as s3d

CONCRETE = ("concrete", "#8D8C87")
STEEL = ("steel", "#5C4030")
HOOD = ("painted_metal", "#4C583E")


def build():
    parts = []
    with s3d.facets(18):
        parts.append(s3d.material(s3d.at(s3d.cylinder("collar_pad", 580, 180), z=0), *CONCRETE))
        parts.append(s3d.material(s3d.at(s3d.cylinder("riser_pipe", 280, 980), z=180), *STEEL))
        parts.append(s3d.material(s3d.at(s3d.cone("mesh_skirt", 460, 120, d2=580), z=1030), *STEEL))
        parts.append(s3d.material(s3d.at(s3d.cone("mushroom_hood", 580, 200, d2=220), z=1150), *HOOD))
    return s3d.assembly("airlock_bunker_snorkel_cap", *parts)
