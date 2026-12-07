"""Twin-coil high-voltage Tesla arc fusion generator (1280x900x2240mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#36404A")
TRIM = ("painted_metal", "#B87A3C")
STEEL = ("steel", "#2D3136")
COPPER = ("copper", "#B86E3C")
CORE = ("light", "#66D9FF")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_base", 1280, 900, 120), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("base_deck", 1177, 810, 80), *MAIN), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("transformer_box", 1049, 666, 760), *MAIN), z=200))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tesla_mast_1", 140, 1080), *COPPER), x=-358, z=960))
        parts.append(s3d.at(s3d.material(s3d.torus("tesla_toroid_1", 320, 76), *TRIM), x=-358, z=2040))
        parts.append(s3d.at(s3d.material(s3d.sphere("arc_node_1", 140), *CORE), x=-358, z=2080))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tesla_mast_2", 140, 1080), *COPPER), x=358, z=960))
        parts.append(s3d.at(s3d.material(s3d.torus("tesla_toroid_2", 320, 76), *TRIM), x=358, z=2040))
        parts.append(s3d.at(s3d.material(s3d.sphere("arc_node_2", 140), *CORE), x=358, z=2080))
    parts.append(s3d.at(s3d.material(s3d.box("control_panel", 320, 64, 420), *TRIM), y=-470, z=640))
    return s3d.assembly("fusion_generator_tesla_coil", *parts)
