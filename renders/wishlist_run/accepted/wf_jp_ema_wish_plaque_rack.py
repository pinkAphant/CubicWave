"""Gable-roofed timber ema wish-plaque shrine rack with 18 hanging tablets."""
import sand3d as s3d

PINE = ("pine", "#B88F58")
DARK_TIMBER = ("walnut", "#5E3A20")
TABLET_A = ("birch", "#E8D5B0")
TABLET_B = ("oak", "#C99A5E")
ROOF_TILE = ("ceramic", "#3A424E")

W, D, H = 1450, 480, 1750


def build():
    parts = []
    # Gable-roofed timber frame (1450 x 480 x 1750)
    for sx in (-1, 1):
        for sy in (-1, 1):
            post = s3d.at(
                s3d.material(s3d.box(f"frame_post_{sx}_{sy}", 76, 76, 1420), *DARK_TIMBER),
                x=sx * 687,
                y=sy * 202,
                z=0,
            )
            parts.append(post)

    # Three horizontal rack rails
    for rz in (320, 680, 1040):
        rail = s3d.at(
            s3d.material(s3d.box(f"rack_rail_{rz}", 1300, 42, 44), *PINE),
            y=-180,
            z=rz,
        )
        parts.append(rail)

    # Gable roof ridge beam + pitched roof slabs
    ridge = s3d.at(
        s3d.material(s3d.box("roof_ridge_beam", 1450, 64, 64), *DARK_TIMBER),
        z=1686,
    )
    parts.append(ridge)

    roof_l = s3d.at(
        s3d.material(s3d.box("roof_slope_l", 1450, 310, 36), *ROOF_TILE),
        y=-115,
        z=1520,
        rx=24,
    )
    roof_r = s3d.at(
        s3d.material(s3d.box("roof_slope_r", 1450, 310, 36), *ROOF_TILE),
        y=115,
        z=1520,
        rx=-24,
    )
    parts.extend([roof_l, roof_r])

    # 18 pentagonal wish tablets across 3 rows (6 per row)
    for row_idx, rz in enumerate((364, 724, 1084)):
        for col_idx in range(6):
            tx = -540 + col_idx * 216
            mat = TABLET_A if (row_idx + col_idx) % 2 == 0 else TABLET_B
            tab = s3d.at(
                s3d.material(s3d.box(f"wish_tablet_{row_idx}_{col_idx}", 140, 18, 180), *mat),
                x=tx,
                y=-200,
                z=rz,
            )
            parts.append(tab)

    return s3d.assembly("wf_jp_ema_wish_plaque_rack", *parts)
