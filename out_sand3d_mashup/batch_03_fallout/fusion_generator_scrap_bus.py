"""Salvaged wasteland frame-welded fusion core generator (1140x880x1680mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#724C38")
TRIM = ("painted_metal", "#4D544A")
STEEL = ("steel", "#2D3136")
COPPER = ("copper", "#B86E3C")
CORE = ("light", "#6BFF78")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_base", 1140, 880, 120), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("base_deck", 1048, 792, 80), *MAIN), z=120))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("core_cell_1", 264, 1300), *MAIN), x=-285, y=-220, z=200))
        parts.append(s3d.at(s3d.material(s3d.cylinder("core_glow_1", 281, 180), *CORE), x=-285, y=-220, z=873))
        parts.append(s3d.at(s3d.material(s3d.cylinder("core_cell_2", 264, 1300), *MAIN), x=285, y=-220, z=200))
        parts.append(s3d.at(s3d.material(s3d.cylinder("core_glow_2", 281, 180), *CORE), x=285, y=-220, z=873))
        parts.append(s3d.at(s3d.material(s3d.cylinder("core_cell_3", 264, 1300), *MAIN), x=-285, y=220, z=200))
        parts.append(s3d.at(s3d.material(s3d.cylinder("core_glow_3", 281, 180), *CORE), x=-285, y=220, z=873))
        parts.append(s3d.at(s3d.material(s3d.cylinder("core_cell_4", 264, 1300), *MAIN), x=285, y=220, z=200))
        parts.append(s3d.at(s3d.material(s3d.cylinder("core_glow_4", 281, 180), *CORE), x=285, y=220, z=873))
    parts.append(s3d.at(s3d.material(s3d.box("top_manifold", 980, 721, 180), *TRIM), z=1500))
    parts.append(s3d.at(s3d.material(s3d.box("control_panel", 320, 64, 420), *TRIM), y=-460, z=640))
    return s3d.assembly("fusion_generator_scrap_bus", *parts)
