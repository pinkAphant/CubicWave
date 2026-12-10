"""Industrial gray and safety yellow rooftop parapet corner finial with lightning rod spire."""
import sand3d as s3d

CONCRETE = ("concrete", "#727880")
YELLOW = ("painted_metal", "#e5b822")
STEEL = ("steel", "#34393F")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("finial_plinth", 220, 120), *CONCRETE))
        parts.append(s3d.at(s3d.material(s3d.cylinder("finial_collar", 160, 80), *YELLOW), z=120))
        parts.append(s3d.at(s3d.material(s3d.cone("finial_spire", 120, 1100, d2=16), *YELLOW), z=200))
        parts.append(s3d.at(s3d.material(s3d.sphere("finial_orb", 90), *STEEL), z=1300))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lightning_rod", 24, 300), *STEEL), z=1300))
    return s3d.assembly("roof_haz_parapet_finial", *parts)
