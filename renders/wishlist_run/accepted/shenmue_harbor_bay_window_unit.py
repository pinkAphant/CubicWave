"""Shenmue PS2-style harbor_tin bay window unit seated at z=0: corrugated galvanized tin (#8c969e) and painted teal wood (#3b7a75) real projecting wooden bay window with sill planter box, mullions, and tiled mini-roof. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

TIN = ("brushed_steel", "#8C969E")
TEAL = ("pine", "#3B7A75")
GLASS = ("glass", "#9FD4E8")
TERRA = ("ceramic", "#A64B32")
SOIL = ("soil", "#4A3526")

W, D, H = 1400, 500, 1400


def build():
    parts = []
    # lower tin skirt wall (z=0..620)
    parts.append(s3d.material(s3d.at(s3d.box("bay_skirt_wall", W, 420, 620), y=40, z=0), *TIN))
    # projecting wooden bay box (z=620..1240)
    parts.append(s3d.material(s3d.at(s3d.box("bay_box", W, D, 620), y=-250, z=620), *TEAL))
    # glass pane inset on the front face
    parts.append(s3d.material(s3d.at(s3d.box("bay_glass", W - 200, 20, 420), y=-490, z=720), *GLASS))
    # mullions
    for mx in (-400, 0, 400):
        parts.append(s3d.material(s3d.at(s3d.box(f"mullion_{mx}", 60, 30, 620), x=mx, y=-510, z=620), *TEAL))
    # sill planter box with soil bed
    parts.append(s3d.material(s3d.at(s3d.box("planter_box", 600, 160, 200), y=-590, z=420), *TEAL))
    parts.append(s3d.material(s3d.at(s3d.box("planter_soil", 520, 100, 60), y=-590, z=560), *SOIL))
    # tiled mini-roof: two pitched slabs meeting at the ridge
    parts.append(s3d.material(s3d.at(s3d.box("roof_slope_front", W + 80, 420, 60), y=-250, z=1240, rx=25), *TERRA))
    parts.append(s3d.material(s3d.at(s3d.box("roof_slope_back", W + 80, 420, 60), y=130, z=1240, rx=-25), *TERRA))
    return s3d.assembly("shenmue_harbor_bay_window_unit", *parts)
