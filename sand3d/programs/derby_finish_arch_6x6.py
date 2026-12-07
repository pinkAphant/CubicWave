"""derby_finish_arch_6x6 — 6000 x 1200 x 4200 Downhill Derby Checkered Finish-Line Gantry Arch.

Spans a full 6000 mm road width (X in [-3000, +3000], clear drive-under opening X in [-2400, +2400],
Z in [0, 3200]) with twin checkered/crimson race towers at X = +/-2700 (Y in [-600, +600]),
overhead truss bridge (Z in [3200, 4200]), and a hanging checkered finish banner (banner_flap,
12.0 kg, revolute X, range=(0, 60)) that swings when a flying car part or ragdoll smashes across
the finish line.
"""
import json

import sand3d as s3d
from sand3d import materials as _smat

if not getattr(_smat.look, "_kind_patch", False):
    _orig_look = _smat.look

    def _look_with_kind(tag):
        values = _orig_look(tag)
        if tag is not None and "kind" not in values:
            values["kind"] = json.loads(tag).get("kind")
        return values

    _look_with_kind._kind_patch = True
    _smat.look = _look_with_kind

W, D, H = 6000, 1200, 4200
CRIMSON = ("painted_metal", "#c82428")
STEEL = ("brushed_steel", "#a4adb6")
DARK = ("painted_metal", "#1c2026")
WHITE = ("plastic", "#f4f4ee")
GOLD = ("painted_metal", "#f2b705")

PIECE_META = {
    "colliderMode": "box",
    "mass_kg": {"banner_flap": 12.0},
    "roles": {
        "gantry_truss": "prop",
        "tower_left": "prop",
        "tower_right": "prop",
        "banner_flap": "gate_leaf",
    },
}


def build():
    # Twin crimson race towers at X = +/-2700 (width 600 -> X in [-3000, -2400] and [+2400, +3000], Y in [-600, +600])
    base_l = s3d.at(s3d.box("base_l", 600, D, 240), x=-2700, y=0, z=0)
    col_lf = s3d.at(s3d.box("col_lf", 180, 180, 2960), x=-2700, y=-420, z=240)
    col_lr = s3d.at(s3d.box("col_lr", 180, 180, 2960), x=-2700, y=420, z=240)
    brace_l1 = s3d.at(s3d.box("brace_l1", 140, 840, 120), x=-2700, y=0, z=1100)
    brace_l2 = s3d.at(s3d.box("brace_l2", 140, 840, 120), x=-2700, y=0, z=2100)
    tower_l = s3d.join(base_l, col_lf, col_lr, brace_l1, brace_l2)
    s3d.material(tower_l, *CRIMSON)

    base_r = s3d.at(s3d.box("base_r", 600, D, 240), x=2700, y=0, z=0)
    col_rf = s3d.at(s3d.box("col_rf", 180, 180, 2960), x=2700, y=-420, z=240)
    col_rr = s3d.at(s3d.box("col_rr", 180, 180, 2960), x=2700, y=420, z=240)
    brace_r1 = s3d.at(s3d.box("brace_r1", 140, 840, 120), x=2700, y=0, z=1100)
    brace_r2 = s3d.at(s3d.box("brace_r2", 140, 840, 120), x=2700, y=0, z=2100)
    tower_r = s3d.join(base_r, col_rf, col_rr, brace_r1, brace_r2)
    s3d.material(tower_r, *CRIMSON)

    # Overhead steel truss bridge (Z in [3200, 4200], X in [-3000, +3000], Y in [-520, +520])
    chord_bot_f = s3d.at(s3d.box("gantry_truss", W, 160, 160), x=0, y=-420, z=3200)
    chord_bot_r = s3d.at(s3d.box("chord_bot_r", W, 160, 160), x=0, y=420, z=3200)
    chord_top_f = s3d.at(s3d.box("chord_top_f", W, 160, 160), x=0, y=-420, z=4040)
    chord_top_r = s3d.at(s3d.box("chord_top_r", W, 160, 160), x=0, y=420, z=4040)
    truss = s3d.join(chord_bot_f, chord_bot_r, chord_top_f, chord_top_r)
    for tx in (-2700, -1800, -900, 0, 900, 1800, 2700):
        strut_f = s3d.at(s3d.box("strut_f", 120, 120, 680), x=tx, y=-420, z=3360)
        strut_r = s3d.at(s3d.box("strut_r", 120, 120, 680), x=tx, y=420, z=3360)
        tie = s3d.at(s3d.box("truss_tie", 120, 840, 120), x=tx, y=0, z=4080)
        truss = s3d.join(truss, strut_f, strut_r, tie)
    s3d.material(truss, *STEEL)

    # Gold trophy header crest & tower race stripes
    crest = s3d.at(s3d.box("finish_crest", 1600, 220, 260), x=0, y=-430, z=3940)
    stripe_l = s3d.at(s3d.box("tower_stripe_l", 420, 220, 1800), x=-2700, y=-420, z=800)
    stripe_r = s3d.at(s3d.box("tower_stripe_r", 420, 220, 1800), x=2700, y=-420, z=800)
    accents = s3d.join(crest, stripe_l, stripe_r)
    s3d.material(accents, *GOLD)

    # Hanging checkered finish banner (banner_flap, 12.0 kg, revolute X, range=(0, 60))
    # Hangs below the overhead bridge inside the upper arch opening (X in [-2200, +2200], Z in [2560, 3200])
    banner_board = s3d.at(s3d.box("banner_board", 4400, 64, 640), x=0, y=0, z=2560)
    s3d.material(banner_board, *WHITE)

    checks = None
    for row, cz in enumerate((2580, 2880)):
        for col in range(-5, 5):
            if (col + row) % 2 == 0:
                cx = col * 420 + 210
                chk = s3d.at(s3d.box("check_tile", 400, 80, 280), x=cx, y=0, z=cz)
                checks = chk if checks is None else s3d.join(checks, chk)
    s3d.material(checks, *DARK)

    banner = s3d.group("banner_flap_group", banner_board, checks)
    s3d.joint("banner_flap", banner, on=s3d.bbox(truss, "-Z"),
              kind="revolute", axis="X", range=(0, 60))

    return s3d.assembly("derby_finish_arch_6x6", truss, tower_l, tower_r, accents, banner)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/derby_finish_arch_6x6.glb")
