"""Double-sided 1990s video-rental VHS and DVD aisle display rack."""
import sand3d as s3d

NAVY = ("painted_metal", "#1C2E54")
YELLOW = ("plastic", "#F4C824")
VHS_COLORS = [
    ("plastic", "#E63946"),
    ("plastic", "#F2C94C"),
    ("plastic", "#2ECC71"),
    ("plastic", "#3498DB"),
    ("plastic", "#F4F4EE"),
    ("plastic", "#22252A"),
]

WIDTH = 1500
DEPTH = 660
HEIGHT = 1640


def build():
    parts = []
    # Dark navy A-base and center spine (z=0..1500)
    base_plate = s3d.at(
        s3d.material(s3d.box("vhs_rack_base", WIDTH, DEPTH, 60), *NAVY),
        z=0,
    )
    spine = s3d.at(
        s3d.material(s3d.box("vhs_rack_spine", WIDTH - 40, 48, 1440), *NAVY),
        z=60,
    )
    # Left & right end frames
    for side, sx in [("left", -730), ("right", 730)]:
        end_frame = s3d.at(
            s3d.material(s3d.box(f"vhs_end_frame_{side}", 40, DEPTH, 1440), *NAVY),
            x=sx,
            z=60,
        )
        parts.append(end_frame)
    parts.extend([base_plate, spine])

    # 4 shelf rows per side (-Y and +Y) stocked with chunky clamshell VHS tape boxes
    shelf_zs = [180, 490, 800, 1110]
    for s_idx, sz in enumerate(shelf_zs):
        for side_sign, side_name in [(-1, "front"), (1, "back")]:
            shelf_y = side_sign * 165
            shelf = s3d.at(
                s3d.material(s3d.box(f"vhs_shelf_{side_name}_{s_idx + 1}", WIDTH - 80, 280, 20), *NAVY),
                y=shelf_y,
                z=sz,
            )
            parts.append(shelf)

            # 10 upright VHS boxes per shelf (30 x 115 x 195 mm)
            for b_idx in range(10):
                bx = -630 + b_idx * 140
                mat = VHS_COLORS[(s_idx + b_idx) % len(VHS_COLORS)]
                tape = s3d.at(
                    s3d.material(s3d.box(f"vhs_box_{side_name}_{s_idx}_{b_idx}", 44, 115, 195), *mat),
                    x=bx,
                    y=shelf_y,
                    z=sz + 20,
                )
                parts.append(tape)

    # Crowned by bold yellow-on-blue genre aisle topper plaque (z=1500..1640)
    topper_frame = s3d.at(
        s3d.material(s3d.box("vhs_topper_frame", 900, 60, 140), *NAVY),
        z=1500,
    )
    topper_sign = s3d.at(
        s3d.material(s3d.box("vhs_topper_sign", 840, 72, 104), *YELLOW),
        z=1518,
    )
    parts.extend([topper_frame, topper_sign])

    return s3d.assembly("video_vhs_aisle_rack", *parts)
