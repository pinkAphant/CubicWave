"""Enclave black-titanium high-output plasma generator (1180x1020x2080mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#22252A")
TRIM = ("painted_metal", "#C83E2B")
STEEL = ("steel", "#2D3136")
COPPER = ("copper", "#B86E3C")
CORE = ("light", "#40F4FF")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_base", 1180, 1020, 120), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("base_deck", 1085, 918, 80), *MAIN), z=120))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("reactor_drum", 652, 1620), *MAIN), z=200))
        parts.append(s3d.at(s3d.material(s3d.cylinder("glow_core_band", 693, 260), *CORE), z=998))
        parts.append(s3d.at(s3d.material(s3d.torus("cooling_ring_1", 734, 56), *COPPER), z=665))
        parts.append(s3d.at(s3d.material(s3d.torus("cooling_ring_2", 734, 56), *COPPER), z=1372))
        parts.append(s3d.at(s3d.material(s3d.dome("top_containment_dome", 612, 260), *TRIM), z=1820))
    parts.append(s3d.at(s3d.material(s3d.box("control_panel", 320, 64, 420), *TRIM), y=-530, z=640))
    return s3d.assembly("fusion_generator_enclave_plasma", *parts)
