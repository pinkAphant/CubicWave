"""Rust C12 cyber skin electric furnace seated at z=0: electric violet (#7b2cbf) and chrome (#cfd4da) industrial electric arc furnace with copper coils, control box, and viewing port. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

VIOLET = ("painted_metal", "#7B2CBF")
CHROME = ("chrome", "#CFD4DA")
COPPER = ("copper", "#C87533")
DARK = ("steel", "#23262A")
GLOW = ("light", "#FF7A2F")

W, D, H = 750, 800, 1300


def build():
    parts = []
    # Violet base plinth with recessed dark hearth bay
    plinth = s3d.box("furnace_plinth", W, D, 420)
    bay = s3d.at(s3d.box("hearth_bay_cut", 420, 300, 260), y=-260, z=80)
    plinth = s3d.cut(plinth, bay)
    parts.append(s3d.material(plinth, *VIOLET))
    parts.append(s3d.material(s3d.at(s3d.box("hearth_embers", 380, 200, 60), y=-250, z=80), *GLOW))

    # Chrome boiler drum with copper induction coils
    with s3d.facets(8):
        drum = s3d.at(s3d.cylinder("boiler_drum", 560, 620), z=420)
        parts.append(s3d.material(drum, *CHROME))
        for i, z in enumerate((520, 640, 760, 880)):
            coil = s3d.at(s3d.torus(f"copper_coil_{i}", 600, 40), z=z)
            parts.append(s3d.material(coil, *COPPER))

    # Violet upper hood + chrome exhaust stack
    hood = s3d.at(s3d.box("upper_hood", 620, 620, 260), z=1040)
    parts.append(s3d.material(hood, *VIOLET))
    with s3d.facets(8):
        stack = s3d.at(s3d.cylinder("exhaust_stack", 220, 220), z=1080)
        parts.append(s3d.material(stack, *CHROME))

    # Side control box with glowing readout
    box = s3d.at(s3d.box("control_box", 120, 300, 400), x=315, z=420)
    parts.append(s3d.material(box, *DARK))
    readout = s3d.at(s3d.box("control_readout", 20, 200, 120), x=375, z=600)
    parts.append(s3d.material(readout, *GLOW))

    return s3d.assembly("c12_cyber_electric_furnace", *parts)
