"""Hydraulic workshop tube & pipe bender stand with tripod base and curved die shoe."""
import sand3d as s3d

STEEL = ("steel", "#45494E")
FRAME = ("painted_metal", "#C65A24")
DIE = ("steel", "#383C40")
CHROME = ("chrome", "#CFD6DC")

W, D, H = 780, 640, 920


def build():
    parts = []
    # Tripod steel base seated at z=0 (780 x 640)
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-360, -290), (360, -290), (0, 290))):
            foot = s3d.at(s3d.material(s3d.cylinder(f"tripod_foot_{i}", 44, 24), *STEEL), x=lx, y=ly, z=0)
            leg = s3d.at(s3d.material(s3d.cylinder(f"tripod_leg_{i}", 32, 320), *STEEL), x=lx, y=ly, z=24)
            parts.extend([foot, leg])

    # Horizontal painted_metal frame (z=320..420)
    frame_base = s3d.at(s3d.material(s3d.box("bender_frame_base", 680, 420, 100), *FRAME), x=0, y=0, z=320)
    frame_upright = s3d.at(s3d.material(s3d.box("bender_frame_upright", 140, 360, 420), *FRAME), x=-240, y=0, z=420)
    parts.extend([frame_base, frame_upright])

    # Central hydraulic ram + curved steel radius die shoe (top at z=920)
    with s3d.facets(14):
        ram = s3d.at(s3d.material(s3d.cylinder("hydraulic_ram", 64, 340), *CHROME), x=120, y=0, z=420)
        die_shoe = s3d.at(s3d.material(s3d.cylinder("radius_die_shoe", 160, 160), *DIE), x=120, y=0, z=760)
        parts.extend([ram, die_shoe])

    return s3d.assembly("welding_pipe_bender_hyd", *parts)
