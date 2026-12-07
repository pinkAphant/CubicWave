"""High-density pharmacy prescription pill dispensary shelving bay."""
import sand3d as s3d

WHITE = ("painted_metal", "#EEF0EE")
AMBER = ("plastic", "#D87B1E")
CAP_WHITE = ("plastic", "#F8F8F5")
BOX_WHITE = ("plastic", "#E2E6E2")


def build():
    parts = []

    # Upright shelving frame (1200 x 440 x 2100)
    left_side = s3d.at(
        s3d.material(s3d.box("rack_upright_left", 36, 440, 2100), *WHITE),
        x=-582,
        y=0,
        z=0,
    )
    right_side = s3d.at(
        s3d.material(s3d.box("rack_upright_right", 36, 440, 2100), *WHITE),
        x=582,
        y=0,
        z=0,
    )
    back_panel = s3d.at(
        s3d.material(s3d.box("rack_back_panel", 1128, 24, 2100), *WHITE),
        x=0,
        y=208,
        z=0,
    )
    base_kick = s3d.at(
        s3d.material(s3d.box("rack_base_kick", 1128, 416, 80), *WHITE),
        x=0,
        y=-12,
        z=0,
    )
    top_cap = s3d.at(
        s3d.material(s3d.box("rack_top_cap", 1128, 416, 32), *WHITE),
        x=0,
        y=-12,
        z=2068,
    )
    parts.extend([left_side, right_side, back_panel, base_kick, top_cap])

    # 6 slanted gravity-feed shelves packed with amber medicine vials & prescription boxes
    for s_idx, sz in enumerate((260, 560, 860, 1160, 1460, 1760)):
        shelf = s3d.at(
            s3d.material(s3d.box(f"gravity_shelf_{s_idx}", 1128, 390, 20), *WHITE),
            x=0,
            y=-10,
            z=sz,
            rx=6,
        )
        parts.append(shelf)

        with s3d.facets(8):
            for v_idx, vx in enumerate((-420, -260, -100)):
                vial = s3d.at(
                    s3d.material(s3d.cylinder(f"amber_vial_{s_idx}_{v_idx}", 48, 86), *AMBER),
                    x=vx,
                    y=-110,
                    z=sz + 4,
                )
                cap = s3d.at(
                    s3d.material(s3d.cylinder(f"vial_cap_{s_idx}_{v_idx}", 52, 14), *CAP_WHITE),
                    x=vx,
                    y=-110,
                    z=sz + 90,
                )
                parts.extend([vial, cap])

        rx_box = s3d.at(
            s3d.material(s3d.box(f"rx_box_stack_{s_idx}", 340, 180, 120), *BOX_WHITE),
            x=280,
            y=-60,
            z=sz + 18,
        )
        parts.append(rx_box)

    return s3d.assembly("pharma_pill_dispensary_rack", *parts)
