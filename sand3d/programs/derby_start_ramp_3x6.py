"""derby_start_ramp_3x6 — 3000 x 6000 x 1500 Downhill Derby Starting Ramp & Drop-Gate.

Spans two C12 bays (X = 3000, Y = 6000, Z = 1500). Elevated 1200 mm staging platform at
the rear (y in [1000, 3000], deck at z = 1200) with timber side guardrails reaching exact
z = 1500 mm, transitioning into a steep 4000 mm downhill timber launch ramp (y in [-3000, +1000],
descending smoothly from z = 1200 down to z = 0 at y = -3000), equipped with a hinged
checkered/hazard starting drop-bar gate (gate_drop, 18.0 kg, revolute X, range=(0, 90)).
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

W, L, H = 3000, 6000, 1500
DECK_Z = 1200
TIMBER = ("pine", "#b87a3d")
FRAME = ("oak", "#7a4e24")
HAZARD = ("painted_metal", "#f2b705")
DARK = ("painted_metal", "#1d2228")

PIECE_META = {
    "colliderMode": "trimesh",
    "mass_kg": {"gate_drop": 18.0},
    "roles": {
        "ramp_deck": "floor",
        "trestle_frame": "prop",
        "gate_drop": "gate_leaf",
    },
}


def _ramp_side_profile():
    # (y, z) profile extruded along X by W = 3000 mm after ry=90, rz=90 alignment
    # Better: use (x_prof, y_prof) where x_prof = Y in [-3000, 3000], y_prof = Z in [0, 1200],
    # extruded by W = 3000, then rx=90, rz=90 -> X in [-1500, 1500], Y in [-3000, 3000], Z in [0, 1200]
    return [
        (-3000, 0),
        (-2600, 0),
        (1000, 1020),
        (1000, 0),
        (1240, 0),
        (1240, 1020),
        (2760, 1020),
        (2760, 0),
        (3000, 0),
        (3000, 1200),
        (1000, 1200),
        (-3000, 24),
    ]


def build():
    # Continuous timber staging deck (y in [1000, 3000], z = 1200) + 4000 mm downhill launch ramp (y in [-3000, 1000])
    # Extrude in XY, then rx=90, rz=90 maps (xp, yp, zp) -> (zp, xp, yp)
    ramp_raw = s3d.extrude("ramp_deck", s3d.poly(_ramp_side_profile()), W)
    ramp_deck = s3d.at(ramp_raw, rx=90, rz=90, x=-W / 2)
    s3d.material(ramp_deck, *TIMBER)

    # Timber side guardrails on staging platform reaching exact z = 1500 mm + side curb rails along slope
    trestle = None
    for sx in (-W / 2 + 70, W / 2 - 70):
        # Staging guardrail top bar (z in [1420, 1500]) and mid rail
        top_rail = s3d.at(s3d.box("guard_top", 140, 2000, 80), x=sx, y=2000, z=H - 80)
        mid_rail = s3d.at(s3d.box("guard_mid", 100, 1800, 60), x=sx, y=2000, z=1310)
        part = s3d.join(top_rail, mid_rail)
        for py in (1080, 2000, 2920):
            post = s3d.at(s3d.box("guard_post", 140, 160, 300), x=sx, y=py, z=DECK_Z)
            part = s3d.join(part, post)
        # Middle trestle support piers under the slope at y = -800
        pier = s3d.at(s3d.box("slope_pier", 140, 220, 560), x=sx, y=-800, z=0)
        part = s3d.join(part, pier)
        trestle = part if trestle is None else s3d.join(trestle, part)
    # Center divider bumper strip on the staging deck so two Derby Racers stage side-by-side
    divider = s3d.at(s3d.box("lane_divider", 120, 1900, 70), x=0, y=2000, z=DECK_Z)
    cross_beam = s3d.at(s3d.box("cross_beam", W - 280, 180, 160), x=0, y=-800, z=420)
    trestle = s3d.join(trestle, divider, cross_beam)
    s3d.material(trestle, *FRAME)

    # Hinged checkered/hazard starting drop-bar gate at y = 1000 (gate_drop, 18.0 kg, revolute X, 0..90 deg)
    gate_bar = s3d.at(s3d.box("gate_bar", W - 300, 80, 110), x=0, y=1000, z=1320)
    arm_l = s3d.at(s3d.box("gate_arm_l", 70, 90, 220), x=-W / 2 + 185, y=1000, z=1210)
    arm_r = s3d.at(s3d.box("gate_arm_r", 70, 90, 220), x=W / 2 - 185, y=1000, z=1210)
    gate_main = s3d.join(gate_bar, arm_l, arm_r)
    s3d.material(gate_main, *HAZARD)

    stripes = None
    for cx in (-1000, -500, 0, 500, 1000):
        st = s3d.at(s3d.box("hazard_check", 220, 92, 116), x=cx, y=1000, z=1317)
        stripes = st if stripes is None else s3d.join(stripes, st)
    s3d.material(stripes, *DARK)

    gate = s3d.group("gate_drop_group", gate_main, stripes)
    s3d.joint("gate_drop", gate, on=s3d.bbox(ramp_deck, "+Z"),
              kind="revolute", axis="X", range=(0, 90))

    return s3d.assembly("derby_start_ramp_3x6", ramp_deck, trestle, gate)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/derby_start_ramp_3x6.glb")
