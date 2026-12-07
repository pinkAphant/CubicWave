"""bridge_rope_plank_3x3 — walkable Treefort Rope & Plank Suspension Bridge bay (3000 x 3000 x 1100).

Heavy corner anchor posts at X = +/-1400, Y = +/-1400 (200 x 200 x 1100 mm,
so overall bbox is exact 3000 x 3000 x 1100), twin lower rope-lashed stringer
beams (Z in [0, 160]), 9 slatted rough-sawn walkway planks (Z in [120, 200],
spanning exact Y in [-1500, +1500]), and twin knotted hemp rope handrails at
Z = 950 ('rope_rails', 'rope_knots', 'corner_posts', 'post_collars',
'walkway_slats_b', 'walkway_slats_c' in no_collider).
"""
import sand3d as s3d

W, D, H = 3000, 3000, 1100

POST_MAT = ("oak", "#5c4028")
STRINGER_MAT = ("walnut", "#754f2f")
PLANK_A = ("pine", "#9c7044")
PLANK_B = ("pine", "#885e36")
PLANK_C = ("pine", "#ad7f52")
ROPE_MAT = ("fabric", "#c8a96e")
KNOT_MAT = ("fabric", "#a88950")
IRON_MAT = ("painted_metal", "#38322e")

PIECE_META = {
    "no_collider": [
        "rope_rails",
        "rope_knots",
        "corner_posts",
        "post_collars",
        "walkway_slats_b",
        "walkway_slats_c",
    ],
}


def _stringer_beams():
    """Twin longitudinal stringer beams (Z in [0, 160], Y in [-1500, +1500]) & cross-transoms."""
    beams = s3d.material(
        s3d.at(s3d.box("stringer_beams", 180, D, 160), x=-960, y=0, z=0),
        *STRINGER_MAT,
    )
    beams = s3d.join(
        beams,
        s3d.material(
            s3d.at(s3d.box("stringer_r", 180, D, 160), x=+960, y=0, z=0),
            *STRINGER_MAT,
        ),
    )
    # Outrigger cross-transoms at Y = +/-1200 (split around stringers so zero boolean overlap)
    for sy in (-1, 1):
        beams = s3d.join(
            beams,
            s3d.material(
                s3d.at(s3d.box("transom_mid", 1720, 180, 120), x=0, y=sy * 1200, z=0),
                *STRINGER_MAT,
            ),
        )
    return beams


def _walkway_slats():
    """9 slatted rough-sawn timber walkway planks across Y (Z in [120, 200], spanning Y in [-1500, +1500])."""
    # Slats sit cleanly on top of Z = 160 stringers with a 40 mm notch skirt on the outer overhangs,
    # or span Z in [120, 200] where slats 0 and 8 are in group A (exact 3000 x 3000 x 80 collider!).
    slats_a, slats_b, slats_c = None, None, None
    n_planks = 9
    y_centers = [-1360 + i * 340 for i in range(n_planks)]
    # Group assignment so i=0 (y=-1360, half=140 -> -1500) and i=8 (y=+1360, half=140 -> +1500) are in A
    groups = (0, 1, 2, 1, 0, 2, 1, 2, 0)
    for i, yc in enumerate(y_centers):
        # End slats reach exact X in [-1500, +1500] (between corner posts) and Y in [-1500, +1500]
        pw = 2580
        g_idx = groups[i]
        if g_idx == 0:
            bname = "walkway_slats_a" if slats_a is None else f"slat_{i}"
            p = s3d.material(
                s3d.at(s3d.box(bname, pw, 280, 80), x=0, y=yc, z=120),
                *PLANK_A,
            )
            slats_a = p if slats_a is None else s3d.join(slats_a, p)
        elif g_idx == 1:
            bname = "walkway_slats_b" if slats_b is None else f"slat_{i}"
            p = s3d.material(
                s3d.at(s3d.box(bname, pw, 270, 80), x=0, y=yc, z=120),
                *PLANK_B,
            )
            slats_b = p if slats_b is None else s3d.join(slats_b, p)
        else:
            bname = "walkway_slats_c" if slats_c is None else f"slat_{i}"
            p = s3d.material(
                s3d.at(s3d.box(bname, pw, 270, 80), x=0, y=yc, z=120),
                *PLANK_C,
            )
            slats_c = p if slats_c is None else s3d.join(slats_c, p)

    return slats_a, slats_b, slats_c


def _corner_posts():
    """4 heavy corner anchor posts at X = +/-1400, Y = +/-1400 (200 x 200 x 1100 mm, Z in [0, 1100])."""
    posts = None
    collars = None
    for sx in (-1, 1):
        for sy in (-1, 1):
            px, py = sx * 1400, sy * 1400
            p = s3d.material(
                s3d.at(
                    s3d.box("corner_posts" if posts is None else "post", 200, 200, H),
                    x=px, y=py, z=0,
                ),
                *POST_MAT,
            )
            posts = p if posts is None else s3d.join(posts, p)
            # Iron base bolt collar sitting around the post (non-overlapping sleeve on inner face)
            c = s3d.material(
                s3d.at(
                    s3d.box("post_collars" if collars is None else "collar", 60, 180, 90),
                    x=px - sx * 132, y=py, z=110,
                ),
                *IRON_MAT,
            )
            collars = c if collars is None else s3d.join(collars, c)
    # Intermediate mid-span stanchion posts at X = +/-1380, Y = 0 (Z in [120, 1040])
    for sx in (-1, 1):
        mid = s3d.material(
            s3d.at(s3d.box("mid_post", 140, 140, 920), x=sx * 1380, y=0, z=120),
            *POST_MAT,
        )
        posts = s3d.join(posts, mid)
    return posts, collars


def _rope_rails():
    """Twin hemp rope handrails at Z = 950, mid safety ropes at Z = 540, and vertical rope droppers."""
    ropes = None
    knots = None

    def add_rope(name, w, d, h, x, y, z):
        nonlocal ropes
        r = s3d.material(
            s3d.at(s3d.box("rope_rails" if ropes is None else name, w, d, h),
                   x=x, y=y, z=z),
            *ROPE_MAT,
        )
        ropes = r if ropes is None else s3d.join(ropes, r)

    def add_knot(name, w, d, h, x, y, z):
        nonlocal knots
        k = s3d.material(
            s3d.at(s3d.box("rope_knots" if knots is None else name, w, d, h),
                   x=x, y=y, z=z),
            *KNOT_MAT,
        )
        knots = k if knots is None else s3d.join(knots, k)

    for sx in (-1, 1):
        rx = sx * 1380
        # Top hemp handrail at Z = 950 (Z in [920, 980], spanning between corner posts)
        add_rope("handrail_top", 56, 2580, 60, rx, 0, 920)
        # Mid safety rope at Z = 540 (Z in [515, 565])
        add_rope("handrail_mid", 44, 2580, 50, rx, 0, 515)
        # Bottom lashing cable along deck edge at Z = 175
        add_knot("deck_cable", 48, 2580, 48, sx * 1240, 0, 150)

        # Vertical rope dropper lines (non-overlapping segments between top, mid, and deck)
        for y_d in (-1020, -680, -340, 340, 680, 1020):
            add_rope("dropper_lo", 30, 30, 310, rx, y_d, 202)
            add_rope("dropper_hi", 30, 30, 350, rx, y_d, 568)
            add_knot("knot_top", 72, 72, 76, rx, y_d, 982)

    return ropes, knots


def build():
    sa, sb, sc = _walkway_slats()
    posts, collars = _corner_posts()
    ropes, knots = _rope_rails()
    return s3d.assembly(
        "bridge_rope_plank_3x3",
        _stringer_beams(),
        sa,
        sb,
        sc,
        posts,
        collars,
        ropes,
        knots,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/bridge_rope_plank_3x3.glb")
