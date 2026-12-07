"""Casual tabletop flat stack of 5 chunky disc game cases (196x152x86mm)."""
import sand3d as s3d

CASE_SPECS = [
    ("cobalt", ("glossy_plastic", "#2A5FB5"), 0, 0, 0, 0),
    ("crimson", ("glossy_plastic", "#C93832"), 2, -2, 17, 2),
    ("charcoal", ("glossy_plastic", "#2B2E34"), -2, 2, 34, -2),
    ("teal", ("glossy_plastic", "#32868A"), 1, 1, 51, 2),
    ("amber", ("glossy_plastic", "#DF9A2B"), -1, -2, 68, -2),
]


def build():
    cases = []
    for name, mat, cx, cy, cz, rz in CASE_SPECS:
        c = s3d.at(
            s3d.material(s3d.box(f"game_case_{name}", 188, 140, 18), *mat),
            x=cx,
            y=cy,
            z=cz,
            rz=rz,
        )
        cases.append(c)
    return s3d.assembly("game_cases_stack_horizontal", *cases)
