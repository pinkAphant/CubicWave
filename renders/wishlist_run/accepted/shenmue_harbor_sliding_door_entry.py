"""Shenmue PS2-style harbor_tin sliding door entry seated at z=0: corrugated galvanized tin (#8c969e) and painted teal wood (#3b7a75) real wooden sliding entry door frame with glass panes, threshold step, and hanging noren awning. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

W, D, H = 1600, 450, 2150
WOOD = ("walnut", "#5a3b24")
TEAL = ("painted_metal", "#3b7a75")
TIN = ("brushed_steel", "#8c969e")
GLASS = ("glass", "#9fd0e8")
NOREN = ("fabric", "#2b4a6f")
CONCRETE = ("concrete", "#9a9a92")


def build():
    parts = []
    # concrete threshold step
    parts.append(s3d.material(s3d.box("threshold_step", W, D, 60), *CONCRETE))
    # left/right door jambs + top lintel
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"jamb_{sx}", 120, 120, H - 60), *WOOD), x=sx * (W / 2 - 60), z=60))
    parts.append(s3d.at(s3d.material(s3d.box("lintel", W, 120, 140), *WOOD), z=H - 140))
    # sliding door leaf (offset to one side) with glass pane
    leaf_x = -W / 4
    parts.append(s3d.at(s3d.material(s3d.box("door_leaf", W / 2 - 120, 50, H - 200), *TEAL), x=leaf_x, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("door_glass", W / 2 - 320, 20, 700), *GLASS), x=leaf_x, y=-20, z=900))
    # overhead sliding rail
    parts.append(s3d.at(s3d.material(s3d.box("slide_rail", W - 240, 40, 40), *TIN), z=H - 180))
    # hanging noren awning curtain
    parts.append(s3d.at(s3d.material(s3d.box("noren_curtain", W - 240, 20, 420), *NOREN), y=-70, z=H - 560))
    return s3d.assembly("shenmue_harbor_sliding_door_entry", *parts)
