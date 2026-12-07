"""Olive-drab shielded military field fusion generator (1240x840x1460mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#48543C")
TRIM = ("painted_metal", "#2A2E28")
STEEL = ("steel", "#2D3136")
COPPER = ("copper", "#B86E3C")
CORE = ("light", "#4BFF7A")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_base", 1240, 840, 120), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("base_deck", 1140, 756, 80), *MAIN), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("engine_block", 967, 638, 1100), *MAIN), z=200))
    parts.append(s3d.at(s3d.material(s3d.box("fusion_cell_bay", 220, 672, 320), *CORE), x=-223, z=320))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("exhaust_stack", 110, 320), *STEEL), x=347, y=168, z=1140))
    parts.append(s3d.at(s3d.material(s3d.box("control_panel", 320, 64, 420), *TRIM), y=-440, z=640))
    return s3d.assembly("fusion_generator_military_field", *parts)
