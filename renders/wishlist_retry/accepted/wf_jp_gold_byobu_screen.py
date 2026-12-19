"""Four-panel gold-leaf byobu folding screen with lacquered walnut borders."""
import sand3d as s3d

WIDTH = 1800
DEPTH = 160
HEIGHT = 1550
WALNUT = ("walnut", "#3B2214")
GOLD = ("brass", "#E2B644")

PIECE_META = {
    "dynamic_root": False,
    "root_node": "body",
    "mass_kg": {"body": 34.0},
    "root_extras": {"propRole": "byobu_screen", "socketType": "floor", "contactDots": []},
}


def build():
    parts = []
    for i in range(4):
        x = -675 + i * 450
        y = -30 + i * 20
        for side, sx in (("left", -205), ("right", 205)):
            parts.append(s3d.material(s3d.at(s3d.box(f"body_{i}_{side}", 40, 40, HEIGHT), x=x + sx, y=y, z=0), *WALNUT))
        for name, z in (("bottom", 0), ("top", HEIGHT - 40)):
            parts.append(s3d.material(s3d.at(s3d.box(f"body_{i}_{name}", 370, 40, 40), x=x, y=y, z=z), *WALNUT))
        parts.append(s3d.material(s3d.at(s3d.box(f"body_{i}_gold_panel", 370, 16, HEIGHT - 80), x=x, y=y, z=40), *GOLD))
    return s3d.assembly("wf_jp_gold_byobu_screen", *parts)
