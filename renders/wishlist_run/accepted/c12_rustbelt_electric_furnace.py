"""Rust C12 rustbelt skin electric furnace seated at z=0: flaking oxide (#8b3a2b) and galvanized steel (#9aa2a8) industrial electric arc furnace with copper coils, control box, and viewing port."""
import sand3d as s3d

OXIDE = ("painted_metal", "#8B3A2B")
GALV = ("brushed_steel", "#9AA2A8")
COPPER = ("copper", "#B87333")
EMBER = ("light", "#FF6B1A")
DARK = ("steel", "#2A2E33")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("furnace_base", 750, 120), *OXIDE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("furnace_drum", 620, 780), *OXIDE), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("furnace_collar", 680, 80), *GALV), z=900))
        parts.append(s3d.at(s3d.material(s3d.cone("furnace_hood", 680, 320, d2=220), *GALV), z=980))
        parts.append(s3d.at(s3d.material(s3d.cylinder("exhaust_stack", 180, 320), *DARK), x=180, z=980))
        parts.append(s3d.at(s3d.material(s3d.cylinder("viewing_port", 160, 60), *EMBER), y=-300, z=420, rx=90))
        for i in range(4):
            parts.append(s3d.at(s3d.material(s3d.torus(f"copper_coil_{i}", 640, 28), *COPPER), z=220 + i * 150))
    parts.append(s3d.at(s3d.material(s3d.box("control_box", 220, 160, 320), *GALV), x=340, z=200))
    return s3d.assembly("c12_rustbelt_electric_furnace", *parts)
