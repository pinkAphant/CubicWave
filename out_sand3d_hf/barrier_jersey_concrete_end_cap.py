"""Tapered concrete Jersey barrier sloped end-terminal ramp at z=0 (1500x610x820mm).

Lofts cleanly from a full Jersey barrier cross-section at x=-750 (h=820) down to a low
rounded bullnose crash toe at x=+750 (h=220), fitted with a bolted black-and-yellow
striped painted_metal reflector marker board at the nose.
Materials: concrete, painted_metal, glossy_plastic.
"""
import sand3d as s3d

W, D, H = 1500, 610, 820
CONCRETE = ("concrete", "#8e8a80")
BLACK = ("painted_metal", "#26282c")
YELLOW = ("painted_metal", "#e6b822")
AMBER = ("glossy_plastic", "#e8a01e")


def _section(h, half_base, half_toe, half_crown):
    """Jersey cross-section scaled to height h, as (u, v) = (-z, y) profile points."""
    return [
        (0, -half_base), (0, half_base),
        (-0.40 * h, half_toe), (-h, half_crown), (-h, -half_crown),
        (-0.40 * h, -half_toe),
    ]


def build():
    # Loft stations: full Jersey section at x=-750 tapering to a low bullnose toe.
    stations = (
        (-750, _section(820, 305, 110, 75)),
        (0, _section(460, 240, 95, 65)),
        (750, _section(220, 196, 68, 54)),
    )
    ramp = s3d.loft("concrete_ramp", *[
        s3d.at(s3d.poly(pts), ry=90, x=x) for x, pts in stations
    ])
    ramp = s3d.material(ramp, *CONCRETE)

    # Bolted marker board standing on the nose, black with diagonal yellow stripes.
    board = s3d.at(s3d.box("marker_board", 12, 300, 260), x=694, z=60)
    board = s3d.material(board, *BLACK)
    stripes = []
    for i, (yy, zz) in enumerate(((-90, 110), (0, 170), (90, 230))):
        # rx=45 pivots at the base of the 200mm local Z span: offset so the
        # rotated stripe is centered on (yy, zz).
        st = s3d.at(s3d.box(f"marker_stripe_{i}", 30, 46, 200), x=700 + i * 5, y=yy + 71, z=zz - 71, rx=45)
        stripes.append(s3d.material(st, *YELLOW))
    # Amber glossy reflector button centered on the board.
    button = s3d.at(s3d.box("reflector_button", 14, 60, 60), x=701, y=0, z=260)
    button = s3d.material(button, *AMBER)

    return s3d.assembly("barrier_jersey_concrete_end_cap", ramp, board, *stripes, button)
