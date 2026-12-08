"""Four-panel gold-leaf byobu folding screen with lacquered walnut borders."""
import sand3d as s3d

WIDTH = 1800
DEPTH = 160
HEIGHT = 1550
PANEL_W = 450
PANEL_H = 1450
PANEL_T = 24
BORDER = 42

WALNUT = ("walnut", "#3B2214")
GOLD = ("brass", "#E2B644")


def build():
    parts = []
    for i in range(4):
        cx = -675 + i * 450
        cy = -60 + i * 40
        angle = 0 if i % 2 == 0 else 180
        outer = s3d.at(s3d.box(f"byobu_panel_{i}", PANEL_W, PANEL_T, PANEL_H), x=cx, y=cy, z=0, rz=angle)
        inner = s3d.at(s3d.box(f"byobu_cut_{i}", PANEL_W - 2 * BORDER, PANEL_T + 20, PANEL_H - 2 * BORDER), x=cx, y=cy, z=BORDER, rz=angle)
        parts.append(s3d.material(s3d.cut(outer, inner), *WALNUT))
        leaf = s3d.at(s3d.box(f"gold_leaf_panel_{i}", PANEL_W - 2 * BORDER, 10, PANEL_H - 2 * BORDER), x=cx, y=cy, z=BORDER, rz=angle)
        parts.append(s3d.material(leaf, *GOLD))
    return s3d.assembly("wf_jp_gold_byobu_screen", *parts)
