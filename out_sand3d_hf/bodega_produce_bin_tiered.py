"""Slanted 2-tier supermarket produce display table with 6 fruit bins."""
import sand3d as s3d

STEEL = ("painted_metal", "#2D3136")
PINE = ("pine", "#C89D66")
FRUIT_MATS = [
    ("apple", ("plastic", "#C9302C")),
    ("orange", ("plastic", "#E87A24")),
    ("lime", ("plastic", "#5CA832")),
    ("lemon", ("plastic", "#F0CE36")),
]

WIDTH = 1800
DEPTH = 950
HEIGHT = 1080


def build():
    parts = []
    # Dark-steel skirted base (z=0..640)
    base = s3d.at(
        s3d.material(s3d.box("produce_table_base", WIDTH - 40, DEPTH - 40, 640), *STEEL),
        z=0,
    )
    # Pine side trim planks & top deck (z=640..720)
    deck = s3d.at(
        s3d.material(s3d.box("produce_table_deck", WIDTH, DEPTH, 80), *PINE),
        z=640,
    )
    # Central black painted_metal price-board rail rising to z=1080
    center_post_l = s3d.at(s3d.material(s3d.box("produce_sign_post_l", 32, 32, 260), *STEEL), x=-600, z=720)
    center_post_r = s3d.at(s3d.material(s3d.box("produce_sign_post_r", 32, 32, 260), *STEEL), x=600, z=720)
    sign_board = s3d.at(s3d.material(s3d.box("produce_price_board", 1400, 36, 120), *STEEL), z=960)
    parts.extend([base, deck, center_post_l, center_post_r, sign_board])

    # 6 open crate bins (3 per side) packed with low-poly faceted fruit mounds (facets(8))
    for side_sign, by in [(-1, -240), (1, 240)]:
        for c_idx in range(3):
            bx = -580 + c_idx * 580
            crate_bin = s3d.at(
                s3d.material(s3d.box(f"produce_bin_{side_sign}_{c_idx}", 520, 380, 60), *PINE),
                x=bx,
                y=by,
                z=720,
            )
            parts.append(crate_bin)

            fname, fmat = FRUIT_MATS[(c_idx + (0 if side_sign < 0 else 2)) % len(FRUIT_MATS)]
            with s3d.facets(6):
                for fx_off in (-160, 0, 160):
                    for fy_off in (-80, 80):
                        fruit = s3d.at(
                            s3d.material(s3d.sphere(f"produce_{fname}_{side_sign}_{c_idx}_{fx_off}_{fy_off}", 96), *fmat),
                            x=bx + fx_off,
                            y=by + fy_off,
                            z=760,
                        )
                        parts.append(fruit)

    return s3d.assembly("bodega_produce_bin_tiered", *parts)
