"""smash_barricade_timber_aframe: smashable Type-I folding A-frame timber street barricade at z=0 (1240x680x1060mm).

Twin angled pine A-frame leg pairs (z=0..960, spread 680mm at the floor) with pine cleat blocks, bolted to two horizontal pine reflector boards (1240x32x200 at z=440 and z=740) painted with alternating white and safety-orange chevron blocks, crowned by an amber circular barricade flasher lamp at z=952..1060 on a top crossbar.
"""
import math

import sand3d as s3d

PINE = ("pine", "#B98D54")
STEEL = ("steel", "#6E6E66")
WHITE = ("painted_metal", "#E8E6DE")
ORANGE = ("painted_metal", "#E86A1C")
AMBER = ("light", "#FFB02E")
BEZEL = ("glossy_plastic", "#2A2C30")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "smash_barricade_timber_aframe",
    "mass_kg": {"smash_barricade_timber_aframe": 18.0},
    "root_extras": {"propRole": "smashable_barricade", "socketType": "prop", "contactDots": []},
}

LEG_LEN = 1012
LEG_ANG = 18.435
LEG_X = 500
FOOT_Y = 321
BOARDS = (("low", 440), ("high", 740))
CHEVRON_X = (-420, 0, 420)


def build():
    parts = []
    foot_lift = 20 * math.sin(math.radians(LEG_ANG))
    for side, lx in (("l", -LEG_X), ("r", LEG_X)):
        for face, fy, ang, dx in (("front", FOOT_Y, LEG_ANG, -20), ("back", -FOOT_Y, -LEG_ANG, 20)):
            leg = s3d.material(s3d.box(f"aframe_leg_{side}_{face}", 70, 40, LEG_LEN), *PINE)
            s3d.at(leg, x=lx + dx, y=fy, z=foot_lift, rx=ang)
            parts.append(leg)

    for side, cx in (("l", -LEG_X), ("r", LEG_X)):
        cleat_low = s3d.material(s3d.box(f"cleat_low_{side}", 90, 340, 60), *PINE)
        s3d.at(cleat_low, x=cx, z=510)
        parts.append(cleat_low)
        cleat = s3d.material(s3d.box(f"cleat_high_{side}", 90, 150, 60), *PINE)
        s3d.at(cleat, x=cx, z=810)
        parts.append(cleat)

    crossbar = s3d.material(s3d.box("apex_crossbar", 1100, 60, 40), *PINE)
    s3d.at(crossbar, z=920)
    parts.append(crossbar)

    for tag, z0 in BOARDS:
        board = s3d.material(s3d.box(f"reflector_board_{tag}", 1240, 32, 200), *PINE)
        s3d.at(board, z=z0)
        parts.append(board)
        for face, fy in (("front", 17), ("back", -17)):
            for i, cx in enumerate(CHEVRON_X):
                mat = WHITE if (i + (0 if face == "front" else 1)) % 2 == 0 else ORANGE
                chev = s3d.material(s3d.box(f"chevron_{tag}_{face}_{i}", 140, 12, 180), *mat)
                s3d.at(chev, x=cx, y=fy, z=z0 + 10)
                parts.append(chev)

    base = s3d.material(s3d.box("flasher_base", 110, 90, 68), *STEEL)
    s3d.at(base, z=952)
    parts.append(base)
    with s3d.facets(12):
        lens = s3d.material(s3d.cylinder("flasher_lens", 84, 48), *AMBER)
        s3d.at(lens, z=1012)
        parts.append(lens)
        bezel = s3d.material(s3d.tube("flasher_bezel", 96, 84, 20), *BEZEL)
        s3d.at(bezel, z=1036)
        parts.append(bezel)

    return s3d.assembly("smash_barricade_timber_aframe", *parts)
