"""Wall-backed 5-tier video rental new-release face-out shelf bay."""
import sand3d as s3d

NAVY = ("painted_metal", "#1B2D52")
YELLOW = ("light", "#FFE047")
CASE_COLORS = ["#E63946", "#2A9D8F", "#E9C46A", "#457B9D", "#F4A261", "#9B5DE5"]


def build():
    parts = []

    # Navy stepped wall rack (1800 x 340 x 2050)
    back_wall = s3d.at(
        s3d.material(s3d.box("rack_back_wall", 1800, 32, 2050), *NAVY),
        x=0,
        y=146,
        z=0,
    )
    left_side = s3d.at(
        s3d.material(s3d.box("rack_left_wall", 36, 300, 2050), *NAVY),
        x=-882,
        y=-20,
        z=0,
    )
    right_side = s3d.at(
        s3d.material(s3d.box("rack_right_wall", 36, 300, 2050), *NAVY),
        x=882,
        y=-20,
        z=0,
    )
    base_kick = s3d.at(
        s3d.material(s3d.box("rack_base_plinth", 1728, 300, 120), *NAVY),
        x=0,
        y=-20,
        z=0,
    )
    valance_box = s3d.at(
        s3d.material(s3d.box("new_releases_valance", 1728, 300, 180), *NAVY),
        x=0,
        y=-20,
        z=1870,
    )
    valance_light = s3d.at(
        s3d.material(s3d.box("valance_yellow_sign", 1680, 14, 130), *YELLOW),
        x=0,
        y=-171,
        z=1895,
    )
    parts.extend([back_wall, left_side, right_side, base_kick, valance_box, valance_light])

    # 5 display ledges with forward-facing cassette cover boxes
    for s_idx, sz in enumerate((260, 580, 900, 1220, 1540)):
        ledge = s3d.at(
            s3d.material(s3d.box(f"display_ledge_{s_idx}", 1728, 280, 24), *NAVY),
            x=0,
            y=-2,
            z=sz,
        )
        parts.append(ledge)
        for c_idx in range(6):
            cx = -700 + c_idx * 280
            hexcol = CASE_COLORS[(s_idx + c_idx) % len(CASE_COLORS)]
            cassette_stack = s3d.at(
                s3d.material(
                    s3d.box(f"vhs_case_stack_{s_idx}_{c_idx}", 120, 84, 210),
                    "glossy_plastic",
                    color=hexcol,
                ),
                x=cx,
                y=-60,
                z=sz + 24,
                rx=6,
            )
            parts.append(cassette_stack)

    return s3d.assembly("video_new_release_wall", *parts)
