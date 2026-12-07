"""Vice City sidewalk corner: 3000 x 3000 x 150 — 12-gon curb return, R3.

Where two sidewalk runs meet, the curb sweeps around a 3000 mm curb-return
arc drawn as chords of the regular 12-gon on the module corner: vertices at
every 30 degrees of the circle r = 3000 centred on the inner corner
(-1500, -1500) — the 12th roots of unity, hence cyclotomic. The tile is the
square clipped by that arc: the deck (radius-2500 chord polygon, scored into
1500 mm flags by two joints aligned with the incoming runs) plus a 500 mm
curb-stone band on the 3000 mm chords. Corners of the arc sit on the tile's
edges, so the bbox is exactly 3000 x 3000 x 150; 1500*sqrt(3) = 2598.076 mm
chord offsets are computed, never rounded.
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sand3d as s3d  # noqa: E402
import curb_kit  # noqa: E402

S, H = curb_kit.ACROSS, curb_kit.H
R_OUT, R_IN = 3000, 2500       # curb-return radius, flag field radius
C = (-S / 2, -S / 2)           # arc centre: the module's inner corner
CH = curb_kit.CH
JW, JD = curb_kit.JW, curb_kit.JD
CONCRETE = curb_kit.CONCRETE
CURB = curb_kit.CURB


def P(r, deg):
    a = math.radians(deg)
    return (C[0] + r * math.cos(a), C[1] + r * math.sin(a))


def build():
    deck = s3d.extrude("corner_deck",
                       s3d.poly([C, P(R_IN, 0), P(R_IN, 30), P(R_IN, 60), P(R_IN, 90)]), H)
    band = curb_kit.chamfer_12gon_curb_band(
        "corner_band", center=C, r_out=R_OUT, r_in=R_IN, h=H, ch=CH
    )
    deck = s3d.material(deck, CONCRETE)
    deck = curb_kit.chamfer_corner_back_edge(deck, corner=C, h=H, ch=CH)
    # flag joints on the incoming runs' grids: across-street lines at x = 0 / y = 0
    deck = curb_kit.corner_flag_joints(deck, reach=2260, offset=-430, h=H, jw=JW, jd=JD)
    return s3d.group("sidewalk_corner", deck, band)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/S_Corner_12gon_R3.glb")
