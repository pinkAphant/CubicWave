"""Postwar concrete bay window with planter, mullions, and tiled mini-roof."""
import sand3d as s3d

CONCRETE = ("concrete", "#9A9B97")
RUST = ("painted_metal", "#8F3D2E")
GLASS = ("glass", "#78A8B8")
SOIL = ("soil", "#4A3528")
TILE = ("ceramic", "#6E4036")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("bay_sill_base", 500, 1400, 120), *CONCRETE), x=0, y=0, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("bay_left_pier", 420, 120, 1160), *CONCRETE), x=40, y=-640, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("bay_right_pier", 420, 120, 1160), *CONCRETE), x=40, y=640, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("bay_glass_pane", 24, 1160, 920), *GLASS), x=-150, y=0, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("bay_mullion_left", 40, 40, 960), *RUST), x=-160, y=-300, z=200))
    parts.append(s3d.at(s3d.material(s3d.box("bay_mullion_right", 40, 40, 960), *RUST), x=-160, y=300, z=200))
    parts.append(s3d.at(s3d.material(s3d.box("bay_rust_lintel", 500, 1400, 100), *RUST), x=0, y=0, z=1280))
    parts.append(s3d.at(s3d.material(s3d.box("bay_planter_box", 220, 1000, 220), *RUST), x=-140, y=0, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("bay_planter_soil", 180, 960, 30), *SOIL), x=-140, y=0, z=320))
    parts.append(s3d.at(s3d.material(s3d.box("bay_mini_roof", 500, 1400, 60), *TILE), x=0, y=0, z=1340))
    return s3d.assembly("shenmue_conc_bay_window_unit", *parts)
