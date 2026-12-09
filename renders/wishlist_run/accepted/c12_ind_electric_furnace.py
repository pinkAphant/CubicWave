"""Rust C12 industrial skin electric furnace seated at z=0: safety orange and dark slate industrial electric arc furnace with copper coils, control box, and viewing port.

Envelope: 750 x 800 x 1300 mm (X in [-375, +375], Y in [-400, +400], Z in [0, 1300]).
"""
import sand3d as s3d

ORANGE = ("painted_metal", "#F06418")
SLATE = ("painted_metal", "#2F353B")
COPPER = ("copper", "#C0703C")
STEEL = ("steel", "#343A40")
GLASS = ("glass", "#7A8C96")

W, D, H = 750, 800, 1300


def build():
    parts = []
    # Base skid plate (750 x 800 x 60)
    skid = s3d.at(s3d.material(s3d.box("furnace_skid", W, D, 60), *SLATE), z=0)
    parts.append(skid)

    # Main furnace drum (d=620, z=60..920)
    with s3d.facets(8):
        drum = s3d.at(s3d.material(s3d.cylinder("furnace_drum", 620, 860), *ORANGE), z=60)
        # Top conical cap (z=920..1120)
        cap = s3d.at(s3d.material(s3d.cone("furnace_cap", 620, 200, d2=180), *SLATE), z=920)
        # Exhaust stack (d=160, z=1120..1300)
        stack = s3d.at(s3d.material(s3d.cylinder("exhaust_stack", 160, 180), *STEEL), z=1120)
        parts.extend([drum, cap, stack])

    # Copper induction coils wrapped around drum (3 torus rings at z=220, 420, 620)
    with s3d.facets(8):
        for idx, cz in enumerate((220, 420, 620)):
            coil = s3d.at(
                s3d.material(s3d.torus(f"copper_coil_{idx}", 640, 36), *COPPER),
                z=cz,
            )
            parts.append(coil)

    # Front viewing port + side control box (within X=+-375, Y=+-400)
    with s3d.facets(8):
        port = s3d.at(
            s3d.material(s3d.cylinder("viewing_port", 180, 60), *GLASS),
            x=0, y=-290, z=480, rx=90,
        )
        parts.append(port)

    ctrl_box = s3d.at(s3d.material(s3d.box("control_box", 120, 220, 260), *SLATE), x=315, y=0, z=320)
    parts.append(ctrl_box)

    return s3d.assembly("c12_ind_electric_furnace", *parts)
