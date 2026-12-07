"""sidewalk_hill_slope_3x6 — 3000 x 6000 x 1650 Curbed C12 Hill Sidewalk.

Matches R_HillSlope_6x6 grade (1500 mm rise over 6000 mm Y run, 150 mm curb + concrete flag deck
thickness -> z in [0, 150] at y = -3000 rising to z in [1500, 1650] at y = +3000), with a 500 mm
curb band along the street edge (+X) and stepped concrete retaining skirt walls down to z = 0 so
parked cars, pedestrians, and stepped C12 houses sit cleanly along the hill street.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sand3d as s3d  # noqa: E402
import curb_kit  # noqa: E402

W, L, H = curb_kit.ACROSS, curb_kit.STREET, 1650
RISE = 1500
SLAB = curb_kit.H
BAND = curb_kit.BAND
CH = curb_kit.CH
JW, JD = curb_kit.JW, curb_kit.JD
SKIRT_W = 260

CONCRETE = curb_kit.CONCRETE
CURB = curb_kit.CURB
RETAINING = ("concrete", "#787a7e", 0.9)

PIECE_META = {
    "colliderMode": "trimesh",
}


def _z_top(y):
    return SLAB + (y + L / 2) * (RISE / L)


def build():
    # Sloped concrete flag pavement deck (X in [-1500, +1000], Y in [-3000, +3000], thickness 150 mm)
    slope_prof = s3d.poly([(-3000, 0), (3000, RISE), (3000, RISE + SLAB), (-3000, SLAB)])
    deck = s3d.at(s3d.extrude("hill_pavement_deck", slope_prof, W - BAND),
                  rx=90, rz=90, x=-W / 2)
    deck = s3d.split(deck, s3d.Frame((-W / 2, -L / 2, SLAB - CH), (-4, -1, 4)), keep="below")
    tools = []
    for i, yc in enumerate((-1500, 0, 1500)):
        y0, y1 = yc - JW / 2, yc + JW / 2
        z0, z1 = _z_top(y0), _z_top(y1)
        j_prof = s3d.poly([(y0, z0 - JD), (y1, z1 - JD), (y1, z1 + 5), (y0, z0 + 5)])
        tools.append(s3d.at(s3d.extrude(f"joint_{i + 1}", j_prof, W - BAND),
                            rx=90, rz=90, x=-W / 2 - 20))
    for k, (ya, yb) in enumerate(((-L / 2 - 20, -1500 - JW / 2),
                                  (-1500 + JW / 2, -JW / 2),
                                  (JW / 2, 1500 - JW / 2),
                                  (1500 + JW / 2, L / 2 + 20))):
        za, zb = _z_top(ya), _z_top(yb)
        long_prof = s3d.poly([(ya, za - JD), (yb, zb - JD), (yb, zb + 5), (ya, za + 5)])
        tools.append(s3d.at(s3d.extrude(f"joint_long_{k + 1}", long_prof, JW),
                            rx=90, rz=90, x=-JW / 2))
    deck = s3d.cut(deck, *tools)
    s3d.material(deck, CONCRETE)

    # Sloped 500 mm curb band on the street side (X in [+1000, +1500], Y in [-3000, +3000], thickness 150 mm)
    curb = s3d.at(s3d.extrude("hill_curb_band", slope_prof, BAND),
                  rx=90, rz=90, x=W / 2 - BAND)
    curb = s3d.split(curb, s3d.Frame((W / 2, -L / 2, SLAB - CH), (4, -1, 4)), keep="below")
    s3d.material(curb, *CURB)

    # Stepped C12 retaining skirt walls on the building side (-X) and street curb face (+X) down to z = 0
    step_prof = s3d.poly([(-3000, 0), (3000, 0), (3000, RISE)])
    wall_back = s3d.at(s3d.extrude("retaining_skirt_back", step_prof, SKIRT_W),
                       rx=90, rz=90, x=-W / 2)
    wall_front = s3d.at(s3d.extrude("retaining_skirt_curb", step_prof, SKIRT_W),
                        rx=90, rz=90, x=W / 2 - SKIRT_W)
    # 4 stepped C12 house foundation ledges along the back edge (-X) at 375 mm / 750 mm / 1125 mm / 1500 mm
    step1 = s3d.at(s3d.box("step_pilaster_1", 320, 1500, 375), x=-W / 2 + 160, y=-2250, z=0)
    step2 = s3d.at(s3d.box("step_pilaster_2", 320, 1500, 750), x=-W / 2 + 160, y=-750, z=0)
    step3 = s3d.at(s3d.box("step_pilaster_3", 320, 1500, 1125), x=-W / 2 + 160, y=750, z=0)
    step4 = s3d.at(s3d.box("step_pilaster_4", 320, 1500, 1500), x=-W / 2 + 160, y=2250, z=0)
    skirts = s3d.join(wall_back, wall_front, step1, step2, step3, step4)
    # Trim any interior/coplanar overlap with the sloped deck/curb slab while preserving stepped ledges
    slab = s3d.at(s3d.extrude("slab_cut", slope_prof, W + 20), rx=90, rz=90, x=-W / 2 - 10)
    slab = s3d.split(slab, s3d.Frame((-W / 2, -L / 2, SLAB - CH), (-4, -1, 4)), keep="below")
    skirts = s3d.cut(skirts, slab)
    s3d.material(skirts, *RETAINING)

    return s3d.group("sidewalk_hill_slope_3x6", deck, curb, skirts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/S_HillSlope_3x6.glb")
