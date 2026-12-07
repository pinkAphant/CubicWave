"""wall_clubhouse_plank_3x3 — Sandlot / Little Rascals reclaimed lumber clubhouse wall (3000 x 240 x 3000).

200 mm structural timber stud/sheathing core ('wall_core', Y in [-100, +100],
X in [-1500, +1500], Z in [0, 3000]) plus proud exterior horizontal & patched
reclaimed planks projecting to Y = -140 (40 mm proud on -Y, alternating weathered
pine #8c6239, barn red #a8382b, faded teal #3b7a75, and crate ochre #c49a52,
in no_collider).
"""
import sand3d as s3d

W, CORE_T, H = 3000, 200, 3000

CORE_MAT = ("oak", "#6e4c2e")
PINE_MAT = ("pine", "#8c6239")
RED_MAT = ("pine", "#a8382b")
TEAL_MAT = ("pine", "#3b7a75")
OCHRE_MAT = ("pine", "#c49a52")
IRON_MAT = ("painted_metal", "#38322e")

PIECE_META = {
    "no_collider": [
        "plank_cladding",
        "cladding_red",
        "cladding_teal",
        "cladding_ochre",
        "iron_straps",
    ],
}


def _cladding_parts():
    """Proud exterior horizontal & patched reclaimed boards in Y in [-140, -100], grouped by color."""
    buckets = {
        "plank_cladding": (PINE_MAT, []),
        "cladding_red": (RED_MAT, []),
        "cladding_teal": (TEAL_MAT, []),
        "cladding_ochre": (OCHRE_MAT, []),
        "iron_straps": (IRON_MAT, []),
    }

    def add(bucket_key, w, ty, h, x, y, z):
        mat, items = buckets[bucket_key]
        bname = bucket_key if not items else f"{bucket_key}_{len(items)}"
        items.append(s3d.material(s3d.at(s3d.box(bname, w, ty, h), x=x, y=y, z=z), *mat))

    # Corner vertical battens reaching exact Y in [-140, -100] (ty=40, y=-120)
    # and X in [-1500, -1360] / [+1360, +1500]
    add("plank_cladding", 140, 40, H, -1430, -120, 0)
    add("plank_cladding", 140, 40, H, +1430, -120, 0)

    # 12 courses of mismatched reclaimed horizontal planks between the battens
    courses = [
        # (z_base, height, left_bucket, right_bucket, ty_l, ty_r, split_x)
        (0,    240, "plank_cladding", "cladding_ochre", 30, 24, -120),
        (245,  240, "cladding_red",   "plank_cladding", 26, 32, +180),
        (490,  245, "cladding_ochre", "cladding_teal",  32, 26, -260),
        (740,  240, "plank_cladding", "cladding_red",   24, 30, +90),
        (985,  245, "cladding_teal",  "cladding_ochre", 34, 28, -150),
        (1235, 240, "cladding_ochre", "plank_cladding", 26, 32, +240),
        (1480, 245, "cladding_red",   "cladding_teal",  32, 24, -80),
        (1730, 240, "plank_cladding", "cladding_ochre", 28, 34, +140),
        (1975, 245, "cladding_teal",  "cladding_red",   24, 30, -210),
        (2225, 240, "cladding_ochre", "plank_cladding", 32, 26, +110),
        (2470, 250, "plank_cladding", "cladding_teal",  28, 32, -170),
        (2725, 275, "cladding_red",   "cladding_ochre", 34, 30, +60),
    ]
    x_left_edge = -1356
    x_right_edge = +1356
    for zb, ch, b_l, b_r, ty_l, ty_r, sx in courses:
        w_l = (sx - 4) - x_left_edge
        xc_l = 0.5 * (x_left_edge + (sx - 4))
        add(b_l, w_l, ty_l, ch, xc_l, -100 - ty_l / 2.0, zb)

        w_r = x_right_edge - (sx + 4)
        xc_r = 0.5 * ((sx + 4) + x_right_edge)
        add(b_r, w_r, ty_r, ch, xc_r, -100 - ty_r / 2.0, zb)

    # Patched crate-board repairs & iron strap plates nailed in front (Y in [-140, -135])
    add("cladding_ochre", 520, 5, 340, -680, -137.5, 860)
    add("cladding_red",   460, 5, 290, +640, -137.5, 1620)
    add("cladding_teal",  380, 5, 420, -520, -137.5, 2060)
    add("iron_straps",    160, 5, 48,  -120, -137.5, 610)
    add("iron_straps",    160, 5, 48,  +180, -137.5, 1850)

    out = []
    for key in ("plank_cladding", "cladding_red", "cladding_teal", "cladding_ochre", "iron_straps"):
        _, items = buckets[key]
        joined = items[0]
        for p in items[1:]:
            joined = s3d.join(joined, p)
        out.append(joined)
    return out


def build():
    # Structural core: Y in [-100, +100], X in [-1500, +1500], Z in [0, 3000]
    wall_core = s3d.material(
        s3d.at(s3d.box("wall_core", W, CORE_T, H), x=0, y=0, z=0),
        *CORE_MAT,
    )
    return s3d.assembly(
        "wall_clubhouse_plank_3x3",
        wall_core,
        *_cladding_parts(),
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_clubhouse_plank_3x3.glb")
