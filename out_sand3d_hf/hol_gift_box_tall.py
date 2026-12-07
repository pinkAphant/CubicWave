"""Tall wrapped holiday present box with white fabric wrap bands, bow, and gift tag."""
import sand3d as s3d

BODY_W = 212
BODY_D = 212
BODY_H = 290
LID_W = 220
LID_D = 220
LID_H = 50
RIBBON_W = 24
RIBBON_T = 10

EMERALD = ("plastic", "#276E48")
WHITE_WRAP = ("fabric", "#F4F2EC")
TAG_CARD = ("fabric", "#EFE9DA")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("gift_body", BODY_W, BODY_D, BODY_H), *EMERALD), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("gift_lid", LID_W, LID_D, LID_H), *EMERALD), z=BODY_H))

    # Body side ribbons
    hx_b = BODY_W // 2 + RIBBON_T // 2
    hy_b = BODY_D // 2 + RIBBON_T // 2
    parts.append(s3d.at(s3d.material(s3d.box("ribbon_body_px", RIBBON_T, RIBBON_W, BODY_H), *WHITE_WRAP), x=hx_b, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("ribbon_body_nx", RIBBON_T, RIBBON_W, BODY_H), *WHITE_WRAP), x=-hx_b, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("ribbon_body_py", RIBBON_W, RIBBON_T, BODY_H), *WHITE_WRAP), y=hy_b, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("ribbon_body_ny", RIBBON_W, RIBBON_T, BODY_H), *WHITE_WRAP), y=-hy_b, z=0))

    # Lid side ribbons (outer face +-120 -> 240 mm)
    hx_l = LID_W // 2 + RIBBON_T // 2
    hy_l = LID_D // 2 + RIBBON_T // 2
    parts.append(s3d.at(s3d.material(s3d.box("ribbon_lid_px", RIBBON_T, RIBBON_W, LID_H), *WHITE_WRAP), x=hx_l, z=BODY_H))
    parts.append(s3d.at(s3d.material(s3d.box("ribbon_lid_nx", RIBBON_T, RIBBON_W, LID_H), *WHITE_WRAP), x=-hx_l, z=BODY_H))
    parts.append(s3d.at(s3d.material(s3d.box("ribbon_lid_py", RIBBON_W, RIBBON_T, LID_H), *WHITE_WRAP), y=hy_l, z=BODY_H))
    parts.append(s3d.at(s3d.material(s3d.box("ribbon_lid_ny", RIBBON_W, RIBBON_T, LID_H), *WHITE_WRAP), y=-hy_l, z=BODY_H))

    # Top crisscross ribbons (non-overlapping)
    z_top = BODY_H + LID_H
    parts.append(s3d.at(s3d.material(s3d.box("ribbon_top_y", RIBBON_W, LID_D, RIBBON_T), *WHITE_WRAP), z=z_top))
    half_len = (LID_W - RIBBON_W) // 2
    half_cx = (RIBBON_W + half_len) // 2
    parts.append(s3d.at(s3d.material(s3d.box("ribbon_top_px", half_len, RIBBON_W, RIBBON_T), *WHITE_WRAP), x=half_cx, z=z_top))
    parts.append(s3d.at(s3d.material(s3d.box("ribbon_top_nx", half_len, RIBBON_W, RIBBON_T), *WHITE_WRAP), x=-half_cx, z=z_top))

    # Multi-loop top bow (z = 350..390)
    z_bow = z_top + RIBBON_T
    parts.append(s3d.at(s3d.material(s3d.box("bow_knot", 32, 32, 30), *WHITE_WRAP), z=z_bow))
    for i, ang in enumerate((40, 138, 228, 310)):
        z_off = 4 + 4 * i
        lh = (20, 24, 28, 20)[i]
        loop = s3d.material(s3d.wedge(f"bow_loop_{i+1}", 40, 20, lh, top=10), *WHITE_WRAP)
        parts.append(s3d.at(loop, x=36, z=z_bow + z_off, rz=ang))

    # Tiny tilted white gift tag on lid top
    tag = s3d.material(s3d.box("gift_tag", 44, 28, 10), *TAG_CARD)
    parts.append(s3d.at(tag, x=56, y=-54, z=z_top, rz=-24))

    return s3d.assembly("hol_gift_box_tall", *parts)
