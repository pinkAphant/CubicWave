"""Pair of star-spangled cornhole boards with eight beanbags."""
import sand3d as s3d

PINE = ("pine", "#F4F0EA")
RED = ("painted_metal", "#D82228")
BLUE = ("painted_metal", "#2452B8")
FABRIC = ("fabric", "#D82228")

WIDTH = 1280
DEPTH = 1220
HEIGHT = 320


def build():
    parts = []
    for side, cx in [("left", -320), ("right", 320)]:
        board = s3d.at(s3d.material(s3d.box(f"{side}_pine_board", 600, 1200, 24), *PINE), x=cx, y=0, z=296, rx=-12)
        parts.append(board)
        for tag, x, y, w, d, mat in [
            ("star_field", cx, 220, 420, 420, BLUE),
            ("stripe_front", cx, -420, 520, 70, RED),
            ("stripe_back", cx, 420, 520, 70, RED),
        ]:
            parts.append(s3d.at(s3d.material(s3d.box(f"{side}_{tag}", w, d, 10), *mat), x=x, y=y, z=310))
        for tag, x, y in [("front", cx, -480), ("rear", cx, 480)]:
            parts.append(s3d.at(s3d.material(s3d.box(f"{side}_{tag}_folding_leg", 40, 40, 290), *PINE), x=x, y=y, z=0))
    for i in range(8):
        parts.append(s3d.at(s3d.material(s3d.box(f"beanbag_{i + 1}", 100, 100, 24), *FABRIC), x=-450 + (i % 4) * 300, y=-560 + (i // 4) * 120, z=0))
    return s3d.assembly("sd_parade_podium_cornhole_patriotic_pair", *parts)
