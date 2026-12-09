"""Rust C12 ivory skin tool cupboard seated at z=0: aged ivory (#e8e0cf) and walnut (#4e3222) tall wooden tool cupboard with double doors, padlock latch, and blueprint cubby. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

IVORY = ("birch", "#e8e0cf")
WALNUT = ("walnut", "#4e3222")
STEEL = ("brushed_steel", "#aeb5bc")
BLUEPRINT = ("painted_metal", "#2f5d8c")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 500, 800, 80), *WALNUT), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("back_wall", 500, 40, 1370), *IVORY), y=380, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("side_wall_l", 40, 760, 1370), *IVORY), x=-230, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("side_wall_r", 40, 760, 1370), *IVORY), x=230, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("top_cap", 500, 800, 40), *WALNUT), z=1410))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_1", 420, 720, 30), *WALNUT), y=10, z=520))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_2", 420, 720, 30), *WALNUT), y=10, z=960))
    parts.append(s3d.at(s3d.material(s3d.box("door_l", 205, 30, 1290), *IVORY), x=-108, y=-375, z=90))
    parts.append(s3d.at(s3d.material(s3d.box("door_r", 205, 30, 1290), *IVORY), x=108, y=-375, z=90))
    parts.append(s3d.at(s3d.material(s3d.box("padlock_latch", 60, 40, 80), *STEEL), x=0, y=-390, z=700))
    parts.append(s3d.at(s3d.material(s3d.box("blueprint_roll", 360, 60, 60), *BLUEPRINT), y=-100, z=990))
    return s3d.assembly("c12_ivory_tool_cupboard", *parts)
