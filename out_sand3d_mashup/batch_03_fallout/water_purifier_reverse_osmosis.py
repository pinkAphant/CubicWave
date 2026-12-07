"""Pressurized twin-column reverse-osmosis Enclave purifier (1640x1040x2160mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#252930")
TRIM = ("painted_metal", "#4A545E")
STEEL = ("steel", "#2E3238")
GLASS = ("glass", "#D8F4FA")
WATER = ("light", "#38F2FF")
COPPER = ("copper", "#B86E3C")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("unit_base", 1640, 1040, 140), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("control_housing", 590, 960, 1920), *MAIN), x=-492, z=140))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("uv_outer_1", 280, 1840), *GLASS), x=140, z=140))
        parts.append(s3d.at(s3d.material(s3d.cylinder("uv_core_1", 120, 1800), *WATER), x=140, z=160))
        parts.append(s3d.at(s3d.material(s3d.cylinder("uv_outer_2", 280, 1840), *GLASS), x=600, z=140))
        parts.append(s3d.at(s3d.material(s3d.cylinder("uv_core_2", 120, 1800), *WATER), x=600, z=160))
    parts.append(s3d.at(s3d.material(s3d.box("top_manifold", 1600, 920, 140), *TRIM), z=1980))
    return s3d.assembly("water_purifier_reverse_osmosis", *parts)
