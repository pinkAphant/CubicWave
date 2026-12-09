"""Rust C12 copper skin tool cupboard seated at z=0: oxidized copper (#3a8e7e) and hammered bronze (#b87333) tall wooden tool cupboard with double doors, padlock latch, and blueprint cubby. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

WOOD = ("oak", "#7a5a38")
COPPER = ("copper", "#b87333")
OXIDE = ("brushed_steel", "#3a8e7e")
IRON = ("steel", "#3b4046")
PAPER = ("fabric", "#e8e2d0")


def build():
    parts = []
    # Hollowed oak carcass (500 x 800 x 1450)
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 500, 800, 60), *WOOD), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("back_wall", 500, 40, 1390), *WOOD), y=380, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("side_l", 40, 800, 1390), *WOOD), x=-230, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("side_r", 40, 800, 1390), *WOOD), x=230, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("top_cap", 500, 800, 40), *WOOD), z=1410))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_1", 420, 720, 30), *WOOD), z=520))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_2", 420, 720, 30), *WOOD), z=960))

    # Double doors with copper strap hinges and padlock latch
    for sx in (-1, 1):
        door = s3d.at(s3d.material(s3d.box(f"door_{sx}", 220, 30, 1320), *WOOD), x=sx * 115, y=-385, z=70)
        parts.append(door)
        parts.append(s3d.at(s3d.material(s3d.box(f"strap_top_{sx}", 180, 16, 40), *COPPER), x=sx * 115, y=-402, z=1280))
        parts.append(s3d.at(s3d.material(s3d.box(f"strap_bot_{sx}", 180, 16, 40), *COPPER), x=sx * 115, y=-402, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("padlock", 60, 40, 80), *IRON), x=0, y=-410, z=720))

    # Blueprint rolls resting in the open cubby
    with s3d.facets(8):
        for i, bx in enumerate((-120, -40, 40, 120)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"blueprint_{i}", 50, 380), *PAPER), x=bx, y=-100, z=550, rx=90))

    return s3d.assembly("c12_copper_tool_cupboard", *parts)
