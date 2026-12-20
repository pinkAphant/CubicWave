"""Rust C12 ivory skin electric furnace with copper coils and viewing port."""
import sand3d as s3d

IVORY = ("painted_metal", "#E8E0CF")
WALNUT = ("walnut", "#4E3222")
COPPER = ("copper", "#C0723E")
EMBER = ("light", "#FF6820")
DARK = ("steel", "#282A2E")


def build():
    parts = []
    with s3d.facets(8):
        # Base plinth and walnut skirt
        plinth = s3d.at(s3d.material(s3d.box("furnace_plinth", 750, 750, 120), *DARK), z=0)
        skirt = s3d.at(s3d.material(s3d.box("walnut_skirt", 710, 710, 220), *WALNUT), z=120)
        parts.extend([plinth, skirt])

        # Octagonal ivory furnace body
        body = s3d.at(s3d.material(s3d.extrude("ivory_furnace_body", s3d.polygon(8, 680), 720), *IVORY), z=340)
        cap = s3d.at(s3d.material(s3d.extrude("furnace_cap", s3d.polygon(8, 720), 120), *WALNUT), z=1060)
        parts.extend([body, cap])

        # Copper induction coils around mid-body
        for i, cz in enumerate((480, 620, 760)):
            coil = s3d.at(s3d.material(s3d.torus(f"copper_coil_{i}", 620, 36), *COPPER), z=cz)
            parts.append(coil)

        # Front viewing port with glowing ember and side control box
        port_frame = s3d.at(s3d.material(s3d.box("viewing_port", 260, 40, 200), *DARK), y=-330, z=620)
        port_glow = s3d.at(s3d.material(s3d.box("port_ember_glow", 200, 20, 140), *EMBER), y=-342, z=650)
        ctrl_box = s3d.at(s3d.material(s3d.box("control_box", 140, 120, 260), *WALNUT), x=340, z=420)
        parts.extend([port_frame, port_glow, ctrl_box])

    return s3d.assembly("c12_ivory_electric_furnace", *parts)
