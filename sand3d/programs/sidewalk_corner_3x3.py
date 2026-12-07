"""sidewalk_corner_3x3 — 3000 x 3000 x 150 outer 90-degree chamfered sidewalk corner."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sand3d as s3d  # noqa: E402
import curb_kit  # noqa: E402

W, D, H = curb_kit.ACROSS, curb_kit.ACROSS, curb_kit.H
BAND = curb_kit.BAND
CH = curb_kit.CH
JW, JD = curb_kit.JW, curb_kit.JD
CHAMFER = 750
CONCRETE = curb_kit.CONCRETE
CURB = curb_kit.CURB

PIECE_META = {
    "colliderMode": "trimesh",
}


def build():
    # Inner concrete slab chamfered on the +X, +Y street corner
    inner_poly = s3d.poly([
        (-1500, -1500),
        (1500 - BAND, -1500),
        (1500 - BAND, 1500 - BAND - CHAMFER * 0.5),
        (1500 - BAND - CHAMFER * 0.5, 1500 - BAND),
        (-1500, 1500 - BAND),
    ])
    deck = s3d.material(s3d.extrude("corner_deck", inner_poly, H), CONCRETE)
    deck = curb_kit.chamfer_corner_back_edge(deck, corner=(-W / 2, -D / 2), h=H, ch=CH)
    deck = curb_kit.corner_flag_joints(deck, reach=2540, offset=-250, h=H, jw=JW, jd=JD)

    # Wrapping outer curb band along +X and +Y with 45-deg chamfered corner and CH=30 top bevel
    curb_poly = s3d.poly([
        (1500 - BAND, -1500),
        (1500, -1500),
        (1500, 1500 - CHAMFER),
        (1500 - CHAMFER, 1500),
        (-1500, 1500),
        (-1500, 1500 - BAND),
        (1500 - BAND - CHAMFER * 0.5, 1500 - BAND),
        (1500 - BAND, 1500 - BAND - CHAMFER * 0.5),
    ])
    curb = s3d.extrude("corner_curb", curb_poly, H)
    curb = s3d.split(curb, s3d.Frame((1500, 0, H - CH), (1, 0, 1)), keep="below")
    curb = s3d.split(curb, s3d.Frame((0, 1500, H - CH), (0, 1, 1)), keep="below")
    curb = s3d.split(curb, s3d.Frame((1500, 750, H - CH), (1, 1, math.sqrt(2))), keep="below")
    curb = s3d.material(curb, *CURB)
    return s3d.group("sidewalk_corner", deck, curb)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/S_Corner_3x3.glb")
