"""Electrostatic Van de Graaff generator with glass belt housing and chrome dome."""
import sand3d as s3d

MOTOR = ("painted_metal", "#385A78")
GLASS = ("glass", "#CDE4EA")
CHROME = ("chrome", "#CFD6DC")

WIDTH = 580
DEPTH = 580
HEIGHT = 1620


def build():
    parts = []
    with s3d.facets(12):
        base = s3d.at(s3d.cylinder("motor_base", 580, 240), z=0)
        parts.append(s3d.material(base, *MOTOR))
        tube = s3d.at(s3d.cylinder("belt_housing_tube", 220, 920), z=240)
        parts.append(s3d.material(tube, *GLASS))
        collar = s3d.at(s3d.cylinder("dome_collar", 260, 60), z=1160)
        parts.append(s3d.material(collar, *MOTOR))
        dome = s3d.at(s3d.sphere("hv_sphere_dome", 460), z=1160)
        parts.append(s3d.material(dome, *CHROME))
    return s3d.assembly("fusion_van_de_graaff_dome", *parts)
