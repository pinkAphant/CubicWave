"""Postwar concrete double casement window with rust-red shutters and stone sill."""
import sand3d as s3d

CONCRETE = ("concrete", "#9A9B97")
RUST = ("painted_metal", "#8F3D2E")
GLASS = ("glass", "#7A98A8")
STONE = ("concrete", "#B4B2AA")

W, D, H = 1250, 300, 1300


def build():
    parts = []
    # Stone sill at z=0..80
    sill = s3d.at(s3d.material(s3d.box("stone_sill", W, D, 80), *STONE), z=0)
    parts.append(sill)

    # Left & right concrete piers (z=80..1300)
    pier_w = 180
    pier_d = 220
    pier_l = s3d.at(s3d.material(s3d.box("concrete_pier_l", pier_w, pier_d, H - 80), *CONCRETE), x=-(W - pier_w) // 2, y=40, z=80)
    pier_r = s3d.at(s3d.material(s3d.box("concrete_pier_r", pier_w, pier_d, H - 80), *CONCRETE), x=(W - pier_w) // 2, y=40, z=80)
    parts.extend([pier_l, pier_r])

    # Top concrete lintel (z=1120..1300)
    lintel = s3d.at(s3d.material(s3d.box("concrete_lintel", W - 2 * pier_w, pier_d, 180), *CONCRETE), y=40, z=1120)
    parts.append(lintel)

    # Recessed rust-red steel window frame (z=80..1120)
    frame_w = W - 2 * pier_w
    frame_h = 1040
    frame_t = 56
    bot_rail = s3d.at(s3d.material(s3d.box("window_bot_rail", frame_w, 48, frame_t), *RUST), y=20, z=80)
    top_rail = s3d.at(s3d.material(s3d.box("window_top_rail", frame_w, 48, frame_t), *RUST), y=20, z=1120 - frame_t)
    side_l = s3d.at(s3d.material(s3d.box("window_side_l", frame_t, 48, frame_h - 2 * frame_t), *RUST), x=-(frame_w // 2 - frame_t // 2), y=20, z=80 + frame_t)
    side_r = s3d.at(s3d.material(s3d.box("window_side_r", frame_t, 48, frame_h - 2 * frame_t), *RUST), x=(frame_w // 2 - frame_t // 2), y=20, z=80 + frame_t)
    mullion = s3d.at(s3d.material(s3d.box("window_center_mullion", 48, 48, frame_h - 2 * frame_t), *RUST), y=20, z=80 + frame_t)
    parts.extend([bot_rail, top_rail, side_l, side_r, mullion])

    # Glass panes
    pane_w = frame_w // 2 - frame_t - 24
    pane_h = frame_h - 2 * frame_t - 24
    pane_l = s3d.at(s3d.material(s3d.box("window_glass_l", pane_w, 12, pane_h), *GLASS), x=-frame_w // 4, y=20, z=80 + frame_t + 12)
    pane_r = s3d.at(s3d.material(s3d.box("window_glass_r", pane_w, 12, pane_h), *GLASS), x=frame_w // 4, y=20, z=80 + frame_t + 12)
    parts.extend([pane_l, pane_r])

    # Side shutter panels on outer faces of piers
    shut_l = s3d.at(s3d.material(s3d.box("rust_shutter_l", 140, 24, 960), *RUST), x=-(W // 2 - 90), y=-76, z=100)
    shut_r = s3d.at(s3d.material(s3d.box("rust_shutter_r", 140, 24, 960), *RUST), x=(W // 2 - 90), y=-76, z=100)
    parts.extend([shut_l, shut_r])

    return s3d.assembly("shenmue_conc_double_casement_window", *parts)
