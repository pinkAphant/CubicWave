"""Wall-mounted 3-panel diner grooved letterboard menu with illuminated hood canopy."""
import sand3d as s3d

ALU = ("aluminium", "#C4CCD2")
FELT_BLK = ("fabric", "#1C1F22")
STRIP_WHITE = ("plastic", "#F0EFE6")
LIGHT_WARM = ("light", "#FFF2C6")


def build():
    parts = []
    # Brushed aluminium perimeter frame (1800 x 40 x 840)
    parts.append(s3d.at(s3d.material(s3d.box("frame_bottom", 1800, 40, 40), *ALU), y=40, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("frame_top", 1800, 40, 40), *ALU), y=40, z=800))
    for i, sx in enumerate((-880, -290, 290, 880), 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"frame_stile_{i}", 40, 40, 760), *ALU), x=sx, y=40, z=40))

    # 3 matte-black letterboard bays with stepped white plastic header & price-line strips
    for b_idx, bx in enumerate((-585, 0, 585), 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"bay_panel_{b_idx}", 540, 24, 760), *FELT_BLK), x=bx, y=40, z=40))
        for s_idx, sz in enumerate((680, 550, 430, 310, 190), 1):
            w = 420 if s_idx == 1 else 460
            parts.append(s3d.at(s3d.material(s3d.box(f"line_strip_{b_idx}_{s_idx}", w, 12, 24), *STRIP_WHITE), x=bx, y=26, z=sz))

    # Projecting brushed_steel hood canopy + warm glowing illumination bar (y=-60..+60 = 120 mm, z=840..920)
    parts.append(s3d.at(s3d.material(s3d.box("hood_canopy", 1800, 120, 80), *ALU), y=0, z=840))
    parts.append(s3d.at(s3d.material(s3d.box("light_bar", 1720, 24, 16), *LIGHT_WARM), y=-36, z=824))

    return s3d.assembly("diner_menu_board_wall", *parts)
