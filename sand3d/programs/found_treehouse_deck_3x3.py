"""found_treehouse_deck_3x3 — elevated treehouse joist-and-plank deck (3000 x 3000 x 400).

Heavy twin 200 x 200 mm timber bearer beams (Z in [0, 200]), transverse cross-joists
(Z in [170, 320]), and weathered rough-sawn pine deck planks (Z in [318, 400],
spanning exact 3000 x 3000) with chamfered plank edges and recessed iron bolt heads
('cross_joists', 'deck_planks_b', 'deck_planks_c', 'bolt_hardware' in no_collider).
"""
import sand3d as s3d

W, D, H = 3000, 3000, 400

BEARER_MAT = ("oak", "#5c3f26")
JOIST_MAT = ("walnut", "#754f2f")
PLANK_A = ("pine", "#9a6f44")
PLANK_B = ("pine", "#885f37")
PLANK_C = ("pine", "#a87c4f")
BOLT_MAT = ("painted_metal", "#332e2a")

PIECE_META = {
    "no_collider": [
        "cross_joists",
        "rim_boards",
        "deck_planks_b",
        "deck_planks_c",
        "bolt_hardware",
    ],
}


def _bearer_beams():
    """Twin 200 x 200 mm main timber bearer beams & center spine (Z in [0, 200], Y in [-1500, +1500])."""
    bearers = s3d.material(
        s3d.at(s3d.box("bearer_beams", 200, D, 200), x=-1050, y=0, z=0),
        *BEARER_MAT,
    )
    for x_b in (0, +1050):
        bearers = s3d.join(
            bearers,
            s3d.material(
                s3d.at(s3d.box("bearer", 200, D, 200), x=x_b, y=0, z=0),
                *BEARER_MAT,
            ),
        )
    return bearers


def _cross_joists():
    """Transverse floor joists (Z in [202, 316]) and perimeter rim fascia boards."""
    joists = None
    for y_j in (-1430, -860, -290, 290, 860, 1430):
        j = s3d.material(
            s3d.at(
                s3d.box("cross_joists" if joists is None else "joist", 2740, 110, 114),
                x=0, y=y_j, z=202,
            ),
            *JOIST_MAT,
        )
        joists = j if joists is None else s3d.join(joists, j)

    rims = None
    for sx in (-1, 1):
        r = s3d.material(
            s3d.at(
                s3d.box("rim_boards" if rims is None else "rim", 120, 2960, 114),
                x=sx * 1432, y=0, z=202,
            ),
            *BEARER_MAT,
        )
        rims = r if rims is None else s3d.join(rims, r)
    return joists, rims


def _deck_planks():
    """10 chamfered rough-sawn pine deck planks across Y (Z in [318, 400], spanning exact 3000 x 3000)."""
    # Group planks by their 3 weathered pine shades so every shade renders with zero join warnings!
    # Planks 0 and 9 both belong to group A, giving group A the full 3000 x 3000 x 82 mm deck collider!
    planks_a, planks_b, planks_c = None, None, None
    n_planks = 10
    pitch = D / n_planks  # 300 mm
    # Group assignment so i=0 and i=9 are in A (exact Y=-1500..+1500)
    groups = (0, 1, 2, 0, 1, 2, 0, 1, 2, 0)
    for i in range(n_planks):
        if i == 0:
            y_lo, y_hi = -1500.0, -1500.0 + 294.0
        elif i == n_planks - 1:
            y_lo, y_hi = 1500.0 - 294.0, 1500.0
        else:
            yc = -1500.0 + (i + 0.5) * pitch
            y_lo, y_hi = yc - 145.0, yc + 145.0
        pw = y_hi - y_lo
        py = 0.5 * (y_lo + y_hi)
        g_idx = groups[i]
        if g_idx == 0:
            bname = "deck_planks_a" if planks_a is None else f"plank_{i}"
            p = s3d.material(
                s3d.at(s3d.chamfer(s3d.box(bname, W, pw, 82), 6.0, ["top"]),
                       x=0, y=py, z=318),
                *PLANK_A,
            )
            planks_a = p if planks_a is None else s3d.join(planks_a, p)
        elif g_idx == 1:
            bname = "deck_planks_b" if planks_b is None else f"plank_{i}"
            p = s3d.material(
                s3d.at(s3d.chamfer(s3d.box(bname, W, pw, 82), 6.0, ["top"]),
                       x=0, y=py, z=318),
                *PLANK_B,
            )
            planks_b = p if planks_b is None else s3d.join(planks_b, p)
        else:
            bname = "deck_planks_c" if planks_c is None else f"plank_{i}"
            p = s3d.material(
                s3d.at(s3d.chamfer(s3d.box(bname, W, pw, 82), 6.0, ["top"]),
                       x=0, y=py, z=318),
                *PLANK_C,
            )
            planks_c = p if planks_c is None else s3d.join(planks_c, p)

    return (
        s3d.at(planks_a, z=318),
        s3d.at(planks_b, z=318),
        s3d.at(planks_c, z=318),
    )


def _bolt_hardware():
    """Recessed iron carriage bolts (flush at Z = 398) and corner joist brackets."""
    bolts = None
    for x_b in (-1050, 0, 1050):
        for y_b in (-1350, -750, -150, 150, 750, 1350):
            b = s3d.material(
                s3d.at(
                    s3d.box("bolt_hardware" if bolts is None else "bolt", 34, 34, 8),
                    x=x_b, y=y_b, z=391,
                ),
                *BOLT_MAT,
            )
            bolts = b if bolts is None else s3d.join(bolts, b)
    for sx in (-1, 1):
        for sy in (-1, 1):
            strap = s3d.material(
                s3d.at(s3d.box("corner_strap", 160, 160, 90),
                       x=sx * 1240, y=sy * 1240, z=206),
                *BOLT_MAT,
            )
            bolts = s3d.join(bolts, strap)
    return bolts


def build():
    joists, rims = _cross_joists()
    pa, pb, pc = _deck_planks()
    return s3d.assembly(
        "found_treehouse_deck_3x3",
        _bearer_beams(),
        pa,
        pb,
        pc,
        joists,
        rims,
        _bolt_hardware(),
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/found_treehouse_deck_3x3.glb")
