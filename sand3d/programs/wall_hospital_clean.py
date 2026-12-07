"""Dreamcast tower clean hospital wall: chamfered ceramic grid, teal stripe, guards.

3000 x 200 x 3000 wall module (Y in [-100, +100], Y_max = +100 interior flush).
Stainless steel corner edge guards flanking a 3x3 grid of chamfered ceramic
facade tiles over a recessed composite backing and Sega-teal civic stripe.
"""
import sand3d as s3d

W, H, T = 3000, 3000, 200
GUARD_W = 120
BACK_MAT = ("ceramic", "#f4f6f9")
TILE_MAT = ("ceramic", "#ffffff")
TEAL_MAT = ("glossy_plastic", "#16a89b")

PIECE_META = {"no_collider": ["cladding_panels", "teal_stripe"]}


def build():
    mid_w = W - 2 * GUARD_W
    core_panel = s3d.material(
        s3d.at(s3d.box("core_panel", mid_w, 184, H), y=8, z=0),
        *BACK_MAT,
    )

    guard_l = s3d.material(
        s3d.at(s3d.box("guard_l", GUARD_W, T, H), x=-(W / 2 - GUARD_W / 2), y=0, z=0),
        "brushed_steel",
    )
    guard_r = s3d.material(
        s3d.at(s3d.box("guard_r", GUARD_W, T, H), x=+(W / 2 - GUARD_W / 2), y=0, z=0),
        "brushed_steel",
    )

    tiles = []
    rows = ((20, 970), (1010, 980), (2010, 970))
    for r_idx, (z0, rh) in enumerate(rows):
        for c_idx, cx in enumerate((-920, 0, 920)):
            name = "cladding_panels" if (r_idx == 0 and c_idx == 0) else f"tile_{r_idx}_{c_idx}"
            tile = s3d.chamfer(s3d.box(name, 900, 10, rh), 3)
            tile = s3d.material(s3d.at(tile, x=cx, y=-89, z=z0), *TILE_MAT)
            tiles.append(tile)
    cladding_panels = s3d.join(tiles[0], *tiles[1:])

    teal_stripe = s3d.material(
        s3d.at(s3d.box("teal_stripe", mid_w, 6, 220), y=-97, z=1350),
        *TEAL_MAT,
    )

    return s3d.assembly("wall_hospital_clean", core_panel, guard_l, guard_r,
                        cladding_panels, teal_stripe)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_hospital_clean_3x3.glb")
