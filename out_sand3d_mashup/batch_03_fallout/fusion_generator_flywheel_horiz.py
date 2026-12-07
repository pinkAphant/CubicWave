"""Horizontal flywheel-drum industrial fusion plant (1720x980x1520mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#5A4B3C")
TRIM = ("painted_metal", "#3A3E42")
STEEL = ("steel", "#2D3136")
COPPER = ("copper", "#B86E3C")
CORE = ("light", "#FF9A32")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_base", 1720, 980, 120), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("base_deck", 1582, 882, 80), *MAIN), z=120))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("horiz_reactor", 744, 1307), *MAIN), x=-653, z=572, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("core_ring_glow", 764, 180), *CORE), x=-90, z=572, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("control_cabinet", 340, 705, 1200), *TRIM), x=619, z=200))
    parts.append(s3d.at(s3d.material(s3d.box("control_panel", 320, 64, 420), *TRIM), y=-510, z=640))
    return s3d.assembly("fusion_generator_flywheel_horiz", *parts)
