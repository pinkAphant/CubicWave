"""Glowing-UV quartz-tube laboratory water sterilizer (1240x860x1920mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#D4D8D6")
TRIM = ("painted_metal", "#345A7A")
STEEL = ("steel", "#2E3238")
GLASS = ("glass", "#D8F4FA")
WATER = ("light", "#6878FF")
COPPER = ("copper", "#B86E3C")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("unit_base", 1240, 860, 140), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("control_housing", 446, 780, 1680), *MAIN), x=-372, z=140))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("uv_outer_1", 280, 1600), *GLASS), x=140, z=140))
        parts.append(s3d.at(s3d.material(s3d.cylinder("uv_core_1", 120, 1560), *WATER), x=140, z=160))
        parts.append(s3d.at(s3d.material(s3d.cylinder("uv_outer_2", 280, 1600), *GLASS), x=400, z=140))
        parts.append(s3d.at(s3d.material(s3d.cylinder("uv_core_2", 120, 1560), *WATER), x=400, z=160))
    parts.append(s3d.at(s3d.material(s3d.box("top_manifold", 1200, 740, 140), *TRIM), z=1740))
    return s3d.assembly("water_purifier_uv_sterilizer", *parts)
