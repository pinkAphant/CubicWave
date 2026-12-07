"""wall_shopfront_open — open street shopfront doorframe with projecting neon sign box (3000 x 300 x 3000).

Clean 2400 x 2100 walkthrough opening framed by cream ceramic piers and lintel,
crowned by a dark metal header sign box with an offset cyan neon border frame.
"""
import sand3d as s3d

W, H, CORE_T = 3000, 3000, 200
OPEN_W, OPEN_H = 2400, 2100
SIDE_W = (W - OPEN_W) // 2

CERAMIC_CREAM = ("ceramic", "#f0ebe1")
SIGN_DARK = ("painted_metal", "#1c222b")
NEON_CYAN = ("light", "#00e5ff")

PIECE_META = {
    "no_collider": ["sign_neon"],
}


def build():
    panel_left = s3d.material(
        s3d.at(s3d.box("panel_left", SIDE_W, CORE_T, H), x=-(W - SIDE_W) / 2, y=0, z=0),
        *CERAMIC_CREAM,
    )
    panel_right = s3d.material(
        s3d.at(s3d.box("panel_right", SIDE_W, CORE_T, H), x=+(W - SIDE_W) / 2, y=0, z=0),
        *CERAMIC_CREAM,
    )
    lintel = s3d.material(
        s3d.at(s3d.box("lintel", OPEN_W, CORE_T, H - OPEN_H), y=0, z=OPEN_H),
        *CERAMIC_CREAM,
    )

    # Y in [-186, -100] so neon frame occupies [-200, -186] with zero co-planar overlap
    sign_box = s3d.material(
        s3d.at(s3d.box("sign_box", 2600, 86, 520), y=-143, z=2280),
        *SIGN_DARK,
    )

    # 4-sided perimeter neon frame on front of sign_box (Y in [-200, -186])
    sign_neon = s3d.cut(
        s3d.material(
            s3d.at(s3d.box("sign_neon", 2540, 14, 480), y=-193, z=2300),
            *NEON_CYAN,
            emission=1.2,
        ),
        s3d.at(s3d.box("neon_hole", 2492, 30, 432), y=-193, z=2324),
    )

    return s3d.assembly(
        "wall_shopfront_open",
        panel_left,
        panel_right,
        lintel,
        sign_box,
        sign_neon,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_shopfront_open_3x3.glb")
