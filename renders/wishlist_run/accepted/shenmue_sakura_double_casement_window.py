"""Shenmue PS2-style sakuragaoka_moss double casement window seated at z=0: aged pine (#7c5836) and mossy stone (#5c6b57) real double casement window unit with shuttered side panels and stone sill. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

PINE = ("pine", "#7C5836")
MOSS = ("concrete", "#5C6B57")
GLASS = ("glass", "#9ED0EC")
BRASS = ("brass", "#D8A84E")

W, D, H = 1250, 300, 1300


def build():
    parts = []
    # Stone sill & lintel frame
    parts.append(s3d.at(s3d.material(s3d.box("stone_sill", W, D, 120), *MOSS), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stone_lintel", W, D, 120), *MOSS), z=H - 120))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_l", 120, D, H - 240), *MOSS), x=-(W // 2 - 60), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_r", 120, D, H - 240), *MOSS), x=(W // 2 - 60), z=120))

    # Twin pine casement frames with glass panes and brass latches
    for side, cx in [("l", -280), ("r", 280)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"casement_top_{side}", 520, 60, 60), *PINE), x=cx, z=H - 180))
        parts.append(s3d.at(s3d.material(s3d.box(f"casement_bot_{side}", 520, 60, 60), *PINE), x=cx, z=120))
        parts.append(s3d.at(s3d.material(s3d.box(f"casement_stile_{side}", 60, 60, H - 240), *PINE), x=cx - 230, z=120))
        parts.append(s3d.at(s3d.material(s3d.box(f"casement_stile_r_{side}", 60, 60, H - 240), *PINE), x=cx + 230, z=120))
        parts.append(s3d.at(s3d.material(s3d.box(f"glass_pane_{side}", 400, 16, H - 300), *GLASS), x=cx, z=150))
        parts.append(s3d.at(s3d.material(s3d.box(f"brass_latch_{side}", 24, 24, 80), *BRASS), x=cx + (230 if side == "l" else -230), y=-40, z=660))

    return s3d.assembly("shenmue_sakura_double_casement_window", *parts)
