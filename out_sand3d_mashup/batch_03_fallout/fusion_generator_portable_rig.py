"""Compact wasteland skid-mounted portable fusion generator (920x680x1180mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#6B563E")
TRIM = ("painted_metal", "#383A3C")
STEEL = ("steel", "#2D3136")
COPPER = ("copper", "#B86E3C")
CORE = ("light", "#FFB836")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_base", 920, 680, 120), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("base_deck", 846, 612, 80), *MAIN), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("engine_block", 717, 516, 820), *MAIN), z=200))
    parts.append(s3d.at(s3d.material(s3d.box("fusion_cell_bay", 220, 544, 320), *CORE), x=-165, z=320))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("exhaust_stack", 110, 320), *STEEL), x=257, y=136, z=860))
    parts.append(s3d.at(s3d.material(s3d.box("control_panel", 320, 64, 420), *TRIM), y=-360, z=640))
    return s3d.assembly("fusion_generator_portable_rig", *parts)
