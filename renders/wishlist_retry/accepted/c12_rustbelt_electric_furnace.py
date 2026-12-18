"""Rust C12 rustbelt skin electric furnace seated at z=0: flaking oxide (#8b3a2b) and galvanized steel (#9aa2a8) industrial electric arc furnace with copper coils, control box, and viewing port."""
import sand3d as s3d

OXIDE = ("painted_metal", "#8B3A2B")
STEEL = ("brushed_steel", "#9AA2A8")
COPPER = ("copper", "#B87333")
EMBER = ("light", "#FF5A1F")
DARK = ("steel", "#2A2D30")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("furnace_base", 750, 120), *OXIDE))
        parts.append(s3d.at(s3d.material(s3d.cylinder("furnace_vessel", 620, 760), *OXIDE), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("furnace_collar", 660, 60), *STEEL), z=880))
        parts.append(s3d.at(s3d.material(s3d.cone("furnace_hood", 620, 360, d2=180), *STEEL), z=940))
        parts.append(s3d.at(s3d.material(s3d.cylinder("exhaust_stack", 160, 320), *DARK), z=1280))
        parts.append(s3d.at(s3d.material(s3d.cylinder("viewing_port", 120, 80), *EMBER), x=-310, z=480, ry=90))
        for i, z in enumerate((260, 420, 580)):
            parts.append(s3d.at(s3d.material(s3d.torus(f"copper_coil_{i}", 640, 24), *COPPER), z=z))
    parts.append(s3d.at(s3d.material(s3d.box("control_box", 180, 120, 260), *DARK), x=340, z=300))
    parts.append(s3d.at(s3d.material(s3d.box("control_glow", 120, 20, 80), *EMBER), x=340, y=-65, z=420))
    return s3d.assembly("c12_rustbelt_electric_furnace", *parts)
