"""Rust C12 sandstorm skin electric furnace seated at z=0: desert tan (#c8b08a) and matte olive (#555d42) industrial electric arc furnace with copper coils, control box, and viewing port. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

TAN = ("painted_metal", "#C8B08A")
OLIVE = ("painted_metal", "#555D42")
COPPER = ("copper", "#B87333")
STEEL = ("steel", "#343A40")
GLASS = ("glass", "#FFAA2B")

W, D, H = 750, 800, 1300


def build():
    parts = []
    # Base plinth (750 x 800 x 120)
    parts.append(s3d.at(s3d.material(s3d.box("furnace_plinth", W, D, 120), *STEEL), z=0))

    # Main furnace drum (620 dia x 920 tall at z=120..1040)
    with s3d.facets(8):
        drum = s3d.at(s3d.material(s3d.cylinder("furnace_drum", 620, 920), *TAN), z=120)
        parts.append(drum)

        # Copper induction coils (3 torus rings around drum)
        for i, cz in enumerate((280, 520, 760)):
            coil = s3d.at(s3d.material(s3d.torus(f"copper_coil_{i}", 640, 48), *COPPER), z=cz)
            parts.append(coil)

        # Top olive hood (680 x 680 x 260 at z=1040..1300)
        hood = s3d.at(s3d.material(s3d.box("furnace_hood", 680, 680, 260), *OLIVE), z=1040)
        parts.append(hood)

    # Front viewing port (220 x 40 x 220 at y=-310, z=420..640)
    parts.append(s3d.at(s3d.material(s3d.box("viewing_port", 220, 40, 220), *GLASS), y=-310, z=420))

    # Side control box (180 x 160 x 320 at x=+285, z=320..640)
    parts.append(s3d.at(s3d.material(s3d.box("control_box", 180, 160, 320), *OLIVE), x=285, z=320))

    return s3d.assembly("c12_sandstorm_electric_furnace", *parts)
