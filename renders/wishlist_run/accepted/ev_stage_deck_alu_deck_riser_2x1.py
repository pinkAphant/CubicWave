"""Stylized low-poly 2000x1000x620 mm aluminium stage deck riser."""
import sand3d as s3d

ALU = ("aluminium", "#C4CCD4")
GRIP = ("painted_metal", "#1E2024")
STEEL = ("steel", "#2A2E34")


def build():
    parts = []
    # 4 tubular legs at z=0..540
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-920, -420), (920, -420), (-920, 420), (920, 420))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"riser_leg_{i}", 48, 540), *STEEL), x=lx, y=ly, z=0))

    # Extruded aluminium deck frame (2000 x 1000 x 80 at z=540..620)
    frame = s3d.material(s3d.box("alu_deck_frame", 2000, 1000, 80), *ALU)
    parts.append(s3d.at(frame, x=0, y=0, z=540))

    # Dark grip-ply top surface (2000 x 1000 x 10 at z=610..620)
    grip_top = s3d.material(s3d.box("grip_ply_top", 2000, 1000, 10), *GRIP)
    parts.append(s3d.at(grip_top, x=0, y=0, z=610))

    return s3d.assembly("ev_stage_deck_alu_deck_riser_2x1", *parts)
