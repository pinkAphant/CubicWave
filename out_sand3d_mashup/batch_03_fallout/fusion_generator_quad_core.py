"""Heavy quad-core industrial nuclear reactor generator (1640x1180x2120mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#4E5450")
TRIM = ("painted_metal", "#C99E2C")
STEEL = ("steel", "#2D3136")
COPPER = ("copper", "#B86E3C")
CORE = ("light", "#5CFF78")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_base", 1640, 1180, 120), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("base_deck", 1508, 1062, 80), *MAIN), z=120))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("core_cell_1", 354, 1740), *MAIN), x=-410, y=-295, z=200))
        parts.append(s3d.at(s3d.material(s3d.cylinder("core_glow_1", 377, 180), *CORE), x=-410, y=-295, z=1102))
        parts.append(s3d.at(s3d.material(s3d.cylinder("core_cell_2", 354, 1740), *MAIN), x=410, y=-295, z=200))
        parts.append(s3d.at(s3d.material(s3d.cylinder("core_glow_2", 377, 180), *CORE), x=410, y=-295, z=1102))
        parts.append(s3d.at(s3d.material(s3d.cylinder("core_cell_3", 354, 1740), *MAIN), x=-410, y=295, z=200))
        parts.append(s3d.at(s3d.material(s3d.cylinder("core_glow_3", 377, 180), *CORE), x=-410, y=295, z=1102))
        parts.append(s3d.at(s3d.material(s3d.cylinder("core_cell_4", 354, 1740), *MAIN), x=410, y=295, z=200))
        parts.append(s3d.at(s3d.material(s3d.cylinder("core_glow_4", 377, 180), *CORE), x=410, y=295, z=1102))
    parts.append(s3d.at(s3d.material(s3d.box("top_manifold", 1410, 967, 180), *TRIM), z=1940))
    parts.append(s3d.at(s3d.material(s3d.box("control_panel", 320, 64, 420), *TRIM), y=-610, z=640))
    return s3d.assembly("fusion_generator_quad_core", *parts)
