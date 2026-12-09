"""Tilted glass-front shadowbox displaying three mounted morpho butterflies."""
import sand3d as s3d

WALNUT = ("walnut", "#4E301B")
FABRIC = ("fabric", "#F6F2E8")
GLASS = ("glass", "#E6F4FA")
BLUE = ("glossy_plastic", "#2A8CE8")
YELLOW = ("glossy_plastic", "#FFCA3A")
BLACK = ("plastic", "#1E2025")

WIDTH = 240
DEPTH = 180
HEIGHT = 190


def build():
    parts = []
    # Walnut outer frame (240 x 180 x 190)
    bot_rail = s3d.at(
        s3d.material(s3d.box("frame_bottom_rail", WIDTH, DEPTH, 24), *WALNUT),
        z=0,
    )
    top_rail = s3d.at(
        s3d.material(s3d.box("frame_top_rail", WIDTH, DEPTH, 24), *WALNUT),
        z=HEIGHT - 24,
    )
    left_stile = s3d.at(
        s3d.material(s3d.box("frame_left_stile", 24, DEPTH, HEIGHT - 48), *WALNUT),
        x=-(WIDTH // 2 - 12),
        z=24,
    )
    right_stile = s3d.at(
        s3d.material(s3d.box("frame_right_stile", 24, DEPTH, HEIGHT - 48), *WALNUT),
        x=WIDTH // 2 - 12,
        z=24,
    )
    back_board = s3d.at(
        s3d.material(s3d.box("fabric_backing_board", WIDTH - 48, 16, HEIGHT - 48), *FABRIC),
        y=DEPTH // 2 - 20,
        z=24,
    )
    glass_pane = s3d.at(
        s3d.material(s3d.box("glass_front_pane", WIDTH - 48, 6, HEIGHT - 48), *GLASS),
        y=-(DEPTH // 2 - 12),
        z=24,
    )
    parts.extend([bot_rail, top_rail, left_stile, right_stile, back_board, glass_pane])

    # 3 mounted morpho butterflies (2 blue, 1 yellow)
    with s3d.facets(6):
        for idx, (bx, bz, w_mat) in enumerate([
            (-56, 110, BLUE),
            (0, 60, YELLOW),
            (56, 110, BLUE),
        ]):
            body = s3d.at(
                s3d.material(s3d.cylinder(f"butterfly_{idx}_body", 10, 36), *BLACK),
                x=bx,
                y=-20,
                z=bz - 18,
            )
            wing_l = s3d.at(
                s3d.material(s3d.box(f"butterfly_{idx}_wing_l", 42, 8, 48), *w_mat),
                x=bx - 22,
                y=-20,
                z=bz - 24,
                ry=-12,
            )
            wing_r = s3d.at(
                s3d.material(s3d.box(f"butterfly_{idx}_wing_r", 42, 8, 48), *w_mat),
                x=bx + 22,
                y=-20,
                z=bz - 24,
                ry=12,
            )
            parts.extend([body, wing_l, wing_r])

    return s3d.assembly("hobby_butterfly_entomology_frame", *parts)
