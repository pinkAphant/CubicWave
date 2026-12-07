"""Large festive holiday wrapped gift box with crisscross gold ribbon and 4-loop bow."""
import sand3d as s3d

BODY_W = 312
BODY_D = 312
BODY_H = 210
LID_W = 320
LID_D = 320
LID_H = 60
RIBBON_W = 28
RIBBON_T = 10

CRIMSON = ("plastic", "#C9322C")
GOLD = ("velvet", "#E3B543")


def build():
    parts = []
    # Main crimson box body seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("gift_body", BODY_W, BODY_D, BODY_H), *CRIMSON), z=0))
    # Slightly overhanging lid cap
    parts.append(s3d.at(s3d.material(s3d.box("gift_lid", LID_W, LID_D, LID_H), *CRIMSON), z=BODY_H))

    # Vertical gold ribbon bands on body sides (flush at +-156, outer face +-166)
    hx_b = BODY_W // 2 + RIBBON_T // 2
    hy_b = BODY_D // 2 + RIBBON_T // 2
    parts.append(s3d.at(s3d.material(s3d.box("ribbon_body_px", RIBBON_T, RIBBON_W, BODY_H), *GOLD), x=hx_b, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("ribbon_body_nx", RIBBON_T, RIBBON_W, BODY_H), *GOLD), x=-hx_b, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("ribbon_body_py", RIBBON_W, RIBBON_T, BODY_H), *GOLD), y=hy_b, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("ribbon_body_ny", RIBBON_W, RIBBON_T, BODY_H), *GOLD), y=-hy_b, z=0))

    # Vertical gold ribbon bands on lid sides (flush at +-160, outer face +-170 -> 340 mm)
    hx_l = LID_W // 2 + RIBBON_T // 2
    hy_l = LID_D // 2 + RIBBON_T // 2
    parts.append(s3d.at(s3d.material(s3d.box("ribbon_lid_px", RIBBON_T, RIBBON_W, LID_H), *GOLD), x=hx_l, z=BODY_H))
    parts.append(s3d.at(s3d.material(s3d.box("ribbon_lid_nx", RIBBON_T, RIBBON_W, LID_H), *GOLD), x=-hx_l, z=BODY_H))
    parts.append(s3d.at(s3d.material(s3d.box("ribbon_lid_py", RIBBON_W, RIBBON_T, LID_H), *GOLD), y=hy_l, z=BODY_H))
    parts.append(s3d.at(s3d.material(s3d.box("ribbon_lid_ny", RIBBON_W, RIBBON_T, LID_H), *GOLD), y=-hy_l, z=BODY_H))

    # Top crisscross ribbons (non-overlapping)
    z_top = BODY_H + LID_H
    parts.append(s3d.at(s3d.material(s3d.box("ribbon_top_y", RIBBON_W, LID_D, RIBBON_T), *GOLD), z=z_top))
    half_len = (LID_W - RIBBON_W) // 2
    half_cx = (RIBBON_W + half_len) // 2
    parts.append(s3d.at(s3d.material(s3d.box("ribbon_top_px", half_len, RIBBON_W, RIBBON_T), *GOLD), x=half_cx, z=z_top))
    parts.append(s3d.at(s3d.material(s3d.box("ribbon_top_nx", half_len, RIBBON_W, RIBBON_T), *GOLD), x=-half_cx, z=z_top))

    # Chunky 4-loop faceted gold bow (z = 280..320)
    z_bow = z_top + RIBBON_T
    parts.append(s3d.at(s3d.material(s3d.box("bow_knot", 36, 36, 32), *GOLD), z=z_bow))
    for i, ang in enumerate((40, 138, 228, 310)):
        z_off = 4 + 4 * i
        lh = (20, 24, 28, 20)[i]
        loop = s3d.material(s3d.wedge(f"bow_loop_{i+1}", 48, 24, lh, top=12), *GOLD)
        parts.append(s3d.at(loop, x=42, z=z_bow + z_off, rz=ang))

    return s3d.assembly("hol_gift_box_large", *parts)
