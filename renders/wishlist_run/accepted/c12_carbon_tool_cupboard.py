"""Rust C12 carbon skin tool cupboard seated at z=0: woven carbon fiber (#1e2024) and anodized red (#d92b2b) tall wooden tool cupboard with double doors, padlock latch, and blueprint cubby. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

CARBON = ("painted_metal", "#1E2024")
RED = ("painted_metal", "#D92B2B")
STEEL = ("steel", "#34383E")
BRASS = ("brass", "#C99A3E")
PAPER = ("fabric", "#DCE4EC")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 500, 800, 60), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("back", 500, 40, 1390), *CARBON), y=380, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("side_l", 40, 800, 1390), *CARBON), x=-230, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("side_r", 40, 800, 1390), *CARBON), x=230, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("top", 500, 800, 40), *CARBON), z=1410))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_1", 420, 720, 30), *CARBON), z=500))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_2", 420, 720, 30), *CARBON), z=950))
    parts.append(s3d.at(s3d.material(s3d.box("door_l", 205, 30, 1300), *RED), x=-105, y=-385, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("door_r", 205, 30, 1300), *RED), x=105, y=-385, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("handle_l", 20, 40, 120), *BRASS), x=-20, y=-410, z=700))
    parts.append(s3d.at(s3d.material(s3d.box("handle_r", 20, 40, 120), *BRASS), x=20, y=-410, z=700))
    parts.append(s3d.at(s3d.material(s3d.box("padlock", 60, 30, 70), *BRASS), y=-415, z=620))
    parts.append(s3d.at(s3d.material(s3d.box("blueprint_roll", 40, 40, 300), *PAPER), x=-100, y=100, z=980))
    return s3d.assembly("c12_carbon_tool_cupboard", *parts)
