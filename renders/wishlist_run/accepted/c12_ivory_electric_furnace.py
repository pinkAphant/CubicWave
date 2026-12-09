"""Rust C12 ivory skin electric furnace seated at z=0: aged ivory (#e8e0cf) and walnut (#4e3222) industrial electric arc furnace with copper coils, control box, and viewing port. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

IVORY = ("painted_metal", "#E8E0CF")
WALNUT = ("walnut", "#4E3222")
COPPER = ("copper", "#B87333")
STEEL = ("steel", "#343A40")
EMBER = ("light", "#FF5A1F")

W, D, H = 750, 800, 1300


def build():
    parts = []
    # Base plinth (z=0..120)
    parts.append(s3d.material(s3d.at(s3d.box("furnace_plinth", W, D, 120), z=0), *STEEL))

    # Main furnace drum (z=120..920)
    with s3d.facets(8):
        drum = s3d.at(s3d.cylinder("furnace_drum", 620, 800), z=120)
        parts.append(s3d.material(drum, *IVORY))

        # Copper induction coils wrapped around the drum
        for i in range(4):
            coil = s3d.at(s3d.torus(f"copper_coil_{i}", 640, 36), z=220 + i * 180)
            parts.append(s3d.material(coil, *COPPER))

    # Top hood / exhaust stack (z=920..1300)
    parts.append(s3d.material(s3d.at(s3d.box("furnace_hood", 680, 680, 180), z=920), *WALNUT))
    with s3d.facets(8):
        stack = s3d.at(s3d.cylinder("exhaust_stack", 220, 200), z=1100)
        parts.append(s3d.material(stack, *STEEL))

    # Front viewing port with glowing ember interior
    parts.append(s3d.material(s3d.at(s3d.box("viewing_port_frame", 260, 60, 220), y=-320, z=420), *WALNUT))
    parts.append(s3d.material(s3d.at(s3d.box("viewing_port_ember", 180, 20, 140), y=-340, z=460), *EMBER))

    # Side control box
    parts.append(s3d.material(s3d.at(s3d.box("control_box", 140, 220, 320), x=340, z=300), *WALNUT))

    return s3d.assembly("c12_ivory_electric_furnace", *parts)
