"""Spherical magnetic-containment plasma fusion reactor (1420x1420x2180mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#2C3542")
TRIM = ("painted_metal", "#D8A432")
STEEL = ("steel", "#2D3136")
COPPER = ("copper", "#B86E3C")
CORE = ("light", "#4CF2FF")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_base", 1420, 1420, 120), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("base_deck", 1306, 1278, 80), *MAIN), z=120))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_ring", 795, 420), *STEEL), z=200))
        parts.append(s3d.at(s3d.material(s3d.sphere("containment_sphere", 1079), *MAIN), z=600))
        parts.append(s3d.at(s3d.material(s3d.torus("equator_coil", 1192, 84), *COPPER), z=1111))
        parts.append(s3d.at(s3d.material(s3d.cylinder("plasma_band", 1107, 120), *CORE), z=1054))
    parts.append(s3d.at(s3d.material(s3d.box("control_panel", 320, 64, 420), *TRIM), y=-730, z=640))
    return s3d.assembly("fusion_generator_sphere_core", *parts)
