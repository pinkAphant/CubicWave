"""Postwar concrete and rust-red steel sliding entry door with noren awning."""
import sand3d as s3d

CONCRETE = ("concrete", "#9a9b97")
RUST = ("painted_metal", "#8f3d2e")
WOOD = ("walnut", "#5a3822")
GLASS = ("glass", "#8ab4c8")
FABRIC = ("fabric", "#2e4a68")


def build():
    parts = []
    # Concrete threshold step and side jambs seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("threshold_step", 1600, 450, 80), *CONCRETE), y=-200, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_left", 180, 220, 2070), *CONCRETE), x=-710, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_right", 180, 220, 2070), *CONCRETE), x=710, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("lintel_beam", 1600, 220, 180), *CONCRETE), z=2070))

    # Sliding rust-red steel door frame with glass pane
    parts.append(s3d.at(s3d.material(s3d.box("door_stile_l", 70, 60, 1960), *RUST), x=-580, y=20, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("door_stile_r", 70, 60, 1960), *RUST), x=-40, y=20, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("door_rail_top", 540, 60, 80), *RUST), x=-310, y=20, z=1960))
    parts.append(s3d.at(s3d.material(s3d.box("door_rail_bot", 540, 60, 120), *RUST), x=-310, y=20, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("door_glass_pane", 470, 16, 1760), *GLASS), x=-310, y=20, z=200))

    # Overhead sliding rail and hanging noren awning
    parts.append(s3d.at(s3d.material(s3d.box("sliding_track", 1440, 50, 40), *RUST), y=-40, z=2030))
    parts.append(s3d.at(s3d.material(s3d.box("noren_awning", 1440, 24, 320), *FABRIC), y=-120, z=1710))

    return s3d.assembly("shenmue_conc_sliding_door_entry", *parts)
