"""Tidy upright shelf row of 6 chunky keep-case disc game boxes (108x140x192mm)."""
import sand3d as s3d

SPINE_SPECS = [
    ("cobalt", ("glossy_plastic", "#2A5FB5"), ("painted_metal", "#E5E8EC")),
    ("charcoal", ("glossy_plastic", "#2B2E34"), ("painted_metal", "#D9433B")),
    ("crimson", ("glossy_plastic", "#C93832"), ("painted_metal", "#F2EFE8")),
    ("emerald", ("glossy_plastic", "#2F855A"), ("painted_metal", "#E8C547")),
    ("mustard", ("glossy_plastic", "#DFA934"), ("painted_metal", "#284E8A")),
    ("white", ("glossy_plastic", "#EDEAE2"), ("painted_metal", "#3B8686")),
]


def build():
    parts = []
    for i, (name, mat, label_mat) in enumerate(SPINE_SPECS):
        cx = -45 + i * 18
        box = s3d.at(
            s3d.material(s3d.box(f"keep_case_{name}", 18, 140, 192), *mat),
            x=cx,
            y=0,
            z=0,
        )
        spine_label = s3d.at(
            s3d.material(s3d.box(f"spine_label_{name}", 12, 10, 136), *label_mat),
            x=cx,
            y=-66,
            z=28,
        )
        parts.extend([box, spine_label])
    return s3d.assembly("game_cases_stack_vertical", *parts)
