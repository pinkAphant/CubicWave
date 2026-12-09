"""Rust C12 hazmat skin armored door seated at z=0: yellow (#e5b822) and charcoal (#2a2d34) hazard-striped heavy armored door with riveted frame, viewing slit, and locking wheel. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

W, D, H = 950, 120, 2050
YELLOW = ("painted_metal", "#E5B822")
CHARCOAL = ("painted_metal", "#2A2D34")
STEEL = ("steel", "#34383F")
GLASS = ("glass", "#9FD8E8")


def build():
    parts = []
    # heavy steel frame
    parts.append(s3d.at(s3d.material(s3d.box("frame_l", 60, D, H), *STEEL), x=-(W / 2 - 30)))
    parts.append(s3d.at(s3d.material(s3d.box("frame_r", 60, D, H), *STEEL), x=(W / 2 - 30)))
    parts.append(s3d.at(s3d.material(s3d.box("frame_top", W - 120, D, 60), *STEEL), z=H - 60))
    # armored leaf with hazard stripes
    leaf = s3d.at(s3d.material(s3d.box("door_leaf", 830, 80, H - 60), *YELLOW), z=0)
    parts.append(leaf)
    for i, z in enumerate((200, 500, 800, 1100, 1400)):
        parts.append(s3d.at(s3d.material(s3d.box(f"hazard_stripe_{i}", 830, 12, 90), *CHARCOAL), y=-46, z=z))
    # viewing slit
    parts.append(s3d.at(s3d.material(s3d.box("view_slit", 300, 20, 60), *GLASS), y=-46, z=1600))
    # locking wheel
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.torus("lock_wheel", 260, 30), *STEEL), y=-60, z=1000, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lock_hub", 80, 60), *STEEL), y=-40, z=1000, rx=90))
    return s3d.assembly("c12_hazard_armored_door", *parts)
