"""Folded-open safety-yellow wet-floor caution A-frame sign with relief icons."""
import sand3d as s3d

YELLOW = ("glossy_plastic", "#F2C418")
DARK_ICON = ("painted_metal", "#1F2226")

W, D, H = 310, 340, 630


def build():
    parts = []
    # Two opposing tilted 14 mm-thick trapezoidal sign boards meeting at top carry-handle ridge
    for side, sy, rx in (("front", -163, -14), ("back", 163, 14)):
        bot_sec = s3d.at(s3d.rect(310, 14), z=0)
        top_sec = s3d.at(s3d.rect(220, 14), z=626)
        board_raw = s3d.loft(f"caution_board_{side}", bot_sec, top_sec)
        board_raw = s3d.at(s3d.material(board_raw, *YELLOW), x=0, y=sy, z=0, rx=rx)
        handle_cut = s3d.at(s3d.box(f"handle_cutout_{side}", 110, 80, 42), x=0, y=sy * 0.1, z=540)
        board = s3d.cut(board_raw, handle_cut)
        parts.append(board)

        # Dark triangular caution-icon relief plaque on outer face
        plaque = s3d.at(
            s3d.material(s3d.box(f"caution_icon_plaque_{side}", 120, 10, 120), *DARK_ICON),
            x=0, y=sy * 0.56, z=260, rx=rx,
        )
        parts.append(plaque)

    # Top ridge cap joining both boards cleanly
    ridge = s3d.at(s3d.material(s3d.box("aframe_top_ridge", 216, 42, 24), *YELLOW), x=0, y=0, z=606)
    parts.append(ridge)

    return s3d.assembly("bodega_wet_floor_cone", *parts)
