"""Rust C12 rustbelt skin tool cupboard seated at z=0: flaking oxide (#8b3a2b) and galvanized steel (#9aa2a8) tall wooden tool cupboard with double doors, padlock latch, and blueprint cubby. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

OXIDE = ("painted_metal", "#8B3A2B")
GALV = ("brushed_steel", "#9AA2A8")
BLUEPRINT = ("painted_metal", "#2E5A88")
LOCK = ("steel", "#3A3F45")

W, D, H = 500, 800, 1450


def build():
    parts = []
    # carcass: back, sides, top, bottom, mid shelf (open front)
    parts.append(s3d.material(s3d.at(s3d.box("cupboard_back", 24, D - 40, H - 80), y=D / 2 - 12, z=40), *OXIDE))
    for sx in (-1, 1):
        parts.append(s3d.material(s3d.at(s3d.box(f"cupboard_side_{sx}", 24, D - 40, H - 80), x=sx * (W / 2 - 12), z=40), *OXIDE))
    parts.append(s3d.material(s3d.at(s3d.box("cupboard_top", W - 48, D - 40, 24), z=H - 64), *OXIDE))
    parts.append(s3d.material(s3d.at(s3d.box("cupboard_bottom", W - 48, D - 40, 24), z=40), *OXIDE))
    parts.append(s3d.material(s3d.at(s3d.box("cupboard_mid_shelf", W - 48, D - 60, 20), z=700), *OXIDE))
    # plinth feet
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.material(s3d.at(s3d.box(f"foot_{sx}_{sy}", 60, 60, 40), x=sx * (W / 2 - 60), y=sy * (D / 2 - 60), z=0), *LOCK))
    # double doors with recessed panels
    for sx in (-1, 1):
        door = s3d.at(s3d.box(f"door_{sx}", W / 2 - 20, 24, H - 120), x=sx * (W / 4 - 5), y=-D / 2 + 12, z=60)
        door = s3d.cut(door, s3d.at(s3d.box(f"door_recess_{sx}", W / 2 - 120, 12, H - 300), x=sx * (W / 4 - 5), y=-D / 2 + 6, z=150))
        parts.append(s3d.material(door, *OXIDE))
    # padlock latch across the door seam
    parts.append(s3d.material(s3d.at(s3d.box("padlock_latch", 90, 30, 60), y=-D / 2 - 5, z=760), *LOCK))
    with s3d.facets(8):
        parts.append(s3d.material(s3d.at(s3d.cylinder("padlock_body", 56, 30), ry=90, x=-45, y=-D / 2 - 5, z=790), *LOCK))
    # blueprint rolls resting in the open cubby above the mid shelf
    with s3d.facets(8):
        for i, bx in enumerate((-120, 0, 120)):
            parts.append(s3d.material(s3d.at(s3d.cylinder(f"blueprint_roll_{i}", 60, 500), rx=90, x=bx, y=-250, z=750), *BLUEPRINT))
    return s3d.assembly("c12_rustbelt_tool_cupboard", *parts)
