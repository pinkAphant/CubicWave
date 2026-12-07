"""Standing Vault-Tec vertical turbine fusion core generator (1100x960x1980mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#3D5A73")
TRIM = ("painted_metal", "#D6A82E")
STEEL = ("steel", "#2D3136")
COPPER = ("copper", "#B86E3C")
CORE = ("light", "#44E8FF")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_base", 1100, 960, 120), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("base_deck", 1012, 864, 80), *MAIN), z=120))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("reactor_drum", 614, 1520), *MAIN), z=200))
        parts.append(s3d.at(s3d.material(s3d.cylinder("glow_core_band", 652, 260), *CORE), z=950))
        parts.append(s3d.at(s3d.material(s3d.torus("cooling_ring_1", 691, 56), *COPPER), z=633))
        parts.append(s3d.at(s3d.material(s3d.torus("cooling_ring_2", 691, 56), *COPPER), z=1306))
        parts.append(s3d.at(s3d.material(s3d.dome("top_containment_dome", 576, 260), *TRIM), z=1720))
    parts.append(s3d.at(s3d.material(s3d.box("control_panel", 320, 64, 420), *TRIM), y=-500, z=640))
    return s3d.assembly("fusion_generator_vault_turbine", *parts)
