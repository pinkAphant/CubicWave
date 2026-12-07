"""Hyperbolic cooling-tower micro-reactor power unit (1360x1360x2400mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#6D706A")
TRIM = ("painted_metal", "#C89B2E")
STEEL = ("steel", "#2D3136")
COPPER = ("copper", "#B86E3C")
CORE = ("light", "#52FF9A")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_base", 1360, 1360, 120), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("base_deck", 1251, 1224, 80), *MAIN), z=120))
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cone("cooling_lower", 1115, 1152, d2=652), *MAIN), z=200))
        parts.append(s3d.at(s3d.material(s3d.cone("cooling_upper", 652, 1048, d2=870), *TRIM), z=1352))
        parts.append(s3d.at(s3d.material(s3d.cylinder("core_window", 734, 160), *CORE), z=1200))
    parts.append(s3d.at(s3d.material(s3d.box("control_panel", 320, 64, 420), *TRIM), y=-700, z=640))
    return s3d.assembly("fusion_generator_cooling_tower", *parts)
