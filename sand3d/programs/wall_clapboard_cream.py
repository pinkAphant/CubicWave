"""wall_clapboard_cream — cream clapboard siding wall (3000 x 220 x 3000).

Full-height pine backing wall flush at interior Y = +100 mm, stone base plinth,
white corner trim boards & eaves fascia projecting 28 mm toward -Y, and 12
sawtooth-lapped cream clapboard courses (joined into 'clapboards', no_collider).
"""
import sand3d as s3d

W, D, H = 3000, 220, 3000
CORE_T = 192
TRIM_W, PLINTH_H, FASCIA_H = 140, 240, 160
COURSES = 12

CORE_MAT = ("pine", "#e8dec9")
PLINTH_MAT = ("concrete", "#8e8a80")
TRIM_MAT = ("plastic", "#f7f5ef")
BOARD_MAT = ("pine", "#f4ebd9")

PIECE_META = {"no_collider": ["clapboards"]}


def _clapboards():
    """12 beveled clapboard courses extruded across the 2720 mm siding bay."""
    z0, z1 = PLINTH_H, H - FASCIA_H
    zs = [z0 + round(i * (z1 - z0) / COURSES) for i in range(COURSES + 1)]
    pts = [(z0, -90), (z1, -90), (z1, -100)]
    for i in range(COURSES - 1, -1, -1):
        pts.append((zs[i], -116))
        if i > 0:
            pts.append((zs[i], -100))
    span_w = W - 2 * TRIM_W
    boards = s3d.extrude("clapboards", s3d.poly(pts), span_w)
    boards = s3d.at(boards, x=span_w / 2, y=0, z=0, ry=-90)
    return s3d.material(boards, *BOARD_MAT)


def build():
    # Core backing: Y in [-92, +100] (interior face flush at +100)
    core = s3d.material(
        s3d.at(s3d.box("core_wall", W, CORE_T, H), y=100 - CORE_T / 2),
        *CORE_MAT,
    )
    # Exterior trim & plinth: Y in [-120, -92] (zero co-planar overlap with core)
    rel_t = D - CORE_T
    rel_y = -120 + rel_t / 2
    plinth = s3d.material(
        s3d.at(s3d.box("plinth", W, rel_t, PLINTH_H), y=rel_y, z=0),
        *PLINTH_MAT,
    )
    trim_h = H - PLINTH_H
    trim_l = s3d.material(
        s3d.at(s3d.box("trim_l", TRIM_W, rel_t, trim_h),
               x=-(W / 2 - TRIM_W / 2), y=rel_y, z=PLINTH_H),
        *TRIM_MAT,
    )
    trim_r = s3d.material(
        s3d.at(s3d.box("trim_r", TRIM_W, rel_t, trim_h),
               x=+(W / 2 - TRIM_W / 2), y=rel_y, z=PLINTH_H),
        *TRIM_MAT,
    )
    fascia = s3d.material(
        s3d.at(s3d.box("fascia_top", W - 2 * TRIM_W, rel_t, FASCIA_H),
               y=rel_y, z=H - FASCIA_H),
        *TRIM_MAT,
    )
    clapboards = _clapboards()
    return s3d.assembly(
        "wall_clapboard_cream",
        core, plinth, trim_l, trim_r, fascia, clapboards,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_clapboard_cream_3x3.glb")
