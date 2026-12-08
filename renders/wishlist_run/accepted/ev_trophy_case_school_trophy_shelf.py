"""Stylized low-poly 4-bay school trophy corridor display case."""
import sand3d as s3d

OAK = ("oak", "#885C34")
BRASS = ("brass", "#D4A83A")
GLASS = ("glass", "#D8EEF4")
DARK = ("painted_metal", "#2A2E34")

W, D, H = 2200, 450, 1950


def build():
    parts = []
    # Oak plinth base (z=0..120)
    plinth = s3d.at(s3d.material(s3d.box("oak_plinth_base", W, D, 120), *OAK), z=0)
    parts.append(plinth)

    # Oak back panel (z=120..1950)
    back = s3d.at(s3d.material(s3d.box("oak_back_panel", W, 36, H - 120), *OAK), y=D // 2 - 18, z=120)
    parts.append(back)

    # 5 oak vertical dividers (2 outer + 3 inner)
    for idx, dx in enumerate((-1080, -540, 0, 540, 1080)):
        div = s3d.at(s3d.material(s3d.box(f"oak_divider_{idx}", 40, D - 36, H - 120), *OAK), x=dx, y=-18, z=120)
        parts.append(div)

    # Top oak crown (z=1830..1950)
    crown = s3d.at(s3d.material(s3d.box("oak_top_crown", W, D, 120), *OAK), z=1830)
    parts.append(crown)

    # 4 sliding glass door panels across front (y=-205)
    for idx, dx in enumerate((-810, -270, 270, 810)):
        pane = s3d.at(s3d.material(s3d.box(f"glass_door_pane_{idx}", 500, 12, 1690), *GLASS), x=dx, y=-205, z=130)
        parts.append(pane)

    # 9 varied brass trophies & plaques across 4 bays on 3 oak shelves
    with s3d.facets(8):
        for s_idx, sz in enumerate((560, 1020, 1480)):
            shelf = s3d.at(s3d.material(s3d.box(f"oak_shelf_{s_idx}", W - 80, D - 60, 24), *OAK), z=sz)
            parts.append(shelf)

        # Bay 0 (x=-810): 3 trophies
        for t_idx, (tx, th) in enumerate(((-920, 220), (-810, 280), (-700, 200))):
            cup = s3d.at(s3d.material(s3d.cylinder(f"brass_cup_{s_idx}_{t_idx}", 90, th), *BRASS), x=tx, y=20, z=sz + 24)
            parts.append(cup)

        # Bay 1 (x=-270): 3 plaques
        for p_idx in range(3):
            plaque = s3d.at(s3d.material(s3d.box(f"brass_plaque_{s_idx}_{p_idx}", 140, 24, 180), *BRASS), x=-380 + p_idx * 110, y=20, z=sz + 24)
            parts.append(plaque)

        # Bay 2 (x=270): 2 tall cups + 1 plaque
        for t_idx, tx in enumerate((180, 360)):
            cup = s3d.at(s3d.material(s3d.cylinder(f"brass_tall_{s_idx}_{t_idx}", 100, 260), *BRASS), x=tx, y=20, z=sz + 24)
            parts.append(cup)
        plaque = s3d.at(s3d.material(s3d.box(f"brass_mid_{s_idx}", 160, 24, 160), *BRASS), x=500, y=20, z=sz + 24)
        parts.append(plaque)

        # Bay 3 (x=810): 1 wide cup + 2 plaques
        cup = s3d.at(s3d.material(s3d.cylinder(f"brass_wide_{s_idx}", 120, 200), *BRASS), x=700, y=20, z=sz + 24)
        parts.append(cup)
        for p_idx in range(2):
            plaque = s3d.at(s3d.material(s3d.box(f"brass_bay3_{s_idx}_{p_idx}", 130, 24, 170), *BRASS), x=840 + p_idx * 110, y=20, z=sz + 24)
            parts.append(plaque)

    return s3d.assembly("ev_trophy_case_school_trophy_shelf", *parts)
