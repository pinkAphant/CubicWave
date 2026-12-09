"""Rust C12 sandstorm skin tool cupboard seated at z=0: desert tan (#c8b08a) and matte olive (#555d42) tall wooden tool cupboard with double doors, padlock latch, and blueprint cubby. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

WOOD = ("oak", "#c8b08a")
OLIVE = ("painted_metal", "#555d42")
STEEL = ("steel", "#3b4046")
LOCK = ("brass", "#c9a24a")
PAPER = ("fabric", "#e8e2d0")


def build():
    parts = []
    # Hollowed cupboard carcass (500 x 800 x 1450)
    parts.append(s3d.at(s3d.material(s3d.box("back_wall", 500, 40, 1450), *WOOD), y=380, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("side_wall_l", 40, 760, 1450), *WOOD), x=-230, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("side_wall_r", 40, 760, 1450), *WOOD), x=230, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("top_cap", 500, 800, 40), *WOOD), z=1410))
    parts.append(s3d.at(s3d.material(s3d.box("bottom_cap", 500, 800, 40), *WOOD), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_1", 420, 720, 30), *WOOD), z=480))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_2", 420, 720, 30), *WOOD), z=920))

    # Double front doors with padlock latch
    parts.append(s3d.at(s3d.material(s3d.box("door_l", 205, 30, 1360), *WOOD), x=-105, y=-385, z=45))
    parts.append(s3d.at(s3d.material(s3d.box("door_r", 205, 30, 1360), *WOOD), x=105, y=-385, z=45))
    parts.append(s3d.at(s3d.material(s3d.box("padlock_latch", 60, 24, 80), *LOCK), x=0, y=-405, z=720))

    # Blueprint rolls resting in the cubby
    with s3d.facets(8):
        for i, bx in enumerate((-120, -40, 40, 120)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"blueprint_{i}", 48, 320), *PAPER), x=bx, y=-100, z=510))

    return s3d.assembly("c12_sandstorm_tool_cupboard", *parts)
