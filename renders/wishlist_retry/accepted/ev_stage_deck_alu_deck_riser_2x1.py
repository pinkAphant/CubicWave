"""Stylized low-poly 2000x1000x620 mm aluminium stage deck riser seated at z=0."""
import sand3d as s3d

ALU = ("aluminium", "#C4CCD4")
GRIP = ("painted_metal", "#1E2024")
STEEL = ("steel", "#23262C")


def build():
    parts = []
    # 4 tubular legs at z=0..540
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-920, -420), (920, -420), (-920, 420), (920, 420))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"riser_leg_{i}", 48, 540), *STEEL), x=lx, y=ly, z=0))

    # Extruded aluminium stage deck frame (2000 x 1000 x 60 at z=540..600)
    parts.append(s3d.at(s3d.material(s3d.box("stage_deck_frame", 2000, 1000, 60), *ALU), x=0, y=0, z=540))
    # Dark grip-ply top deck (2000 x 1000 x 20 at z=600..620)
    parts.append(s3d.at(s3d.material(s3d.box("grip_ply_top", 2000, 1000, 20), *GRIP), x=0, y=0, z=600))

    return s3d.assembly("ev_stage_deck_alu_deck_riser_2x1", *parts)
