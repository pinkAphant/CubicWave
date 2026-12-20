"""Matsuri kitsune & oni mask display board with 9 painted masks."""
import sand3d as s3d

PINE = ("pine", "#B88F58")
FRAME_DARK = ("walnut", "#4A2E1B")
MASK_WHITE = ("plastic", "#F2EBE0")
MASK_RED = ("painted_metal", "#C93228")
MASK_INK = ("painted_metal", "#22252A")
GOLD = ("brass", "#D8A84E")

WIDTH = 1300
DEPTH = 560
HEIGHT = 1850


def build():
    parts = []
    # A-frame pine pegboard back (z=0..1850)
    for sx in (-1, 1):
        leg = s3d.at(
            s3d.material(s3d.box(f"board_leg_{sx}", 64, 520, 1780), *FRAME_DARK),
            x=sx * 618,
            z=0,
        )
        parts.append(leg)

    back_panel = s3d.at(
        s3d.material(s3d.box("pine_back_panel", WIDTH - 128, 36, HEIGHT - 60), *PINE),
        y=140,
        z=30,
    )
    top_rail = s3d.at(
        s3d.material(s3d.box("top_crown_rail", WIDTH, 60, 70), *FRAME_DARK),
        y=120,
        z=HEIGHT - 70,
    )
    parts.extend([back_panel, top_rail])

    # 9 painted fox, tengu, and demon masks in 3x3 grid
    with s3d.facets(8):
        for row in range(3):
            mz = 320 + row * 520
            for col in range(3):
                mx = -420 + col * 420
                mask_mat = MASK_WHITE if (row + col) % 2 == 0 else MASK_RED
                mask = s3d.at(
                    s3d.material(s3d.box(f"mask_{row}_{col}", 240, 28, 320), *mask_mat),
                    x=mx,
                    y=108,
                    z=mz,
                )
                eye_bar = s3d.at(
                    s3d.material(s3d.box(f"mask_eyes_{row}_{col}", 180, 16, 36), *MASK_INK),
                    x=mx,
                    y=88,
                    z=mz + 140,
                )
                parts.extend([mask, eye_bar])

    return s3d.assembly("wf_jp_mask_vendor_board", *parts)
