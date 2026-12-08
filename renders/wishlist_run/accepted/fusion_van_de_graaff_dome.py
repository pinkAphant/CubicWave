"""Electrostatic Van de Graaff generator with glass belt housing and chrome dome."""
import sand3d as s3d

METAL = ("painted_metal", "#385A78")
GLASS = ("glass", "#CDE4EA")
CHROME = ("chrome", "#CFD6DC")
COPPER = ("copper", "#B87333")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("motor_base", 320, 180), *METAL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lower_collar", 220, 40), *METAL), z=180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("belt_tube", 160, 920), *GLASS), z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("belt_roller", 110, 880), *COPPER), z=240))
        parts.append(s3d.at(s3d.material(s3d.cylinder("upper_collar", 220, 40), *METAL), z=1140))
        parts.append(s3d.at(s3d.material(s3d.sphere("hv_sphere", 460), *CHROME), z=1160))
    return s3d.assembly("fusion_van_de_graaff_dome", *parts)
