"""prop_scooter — 700 x 360 x 860 Pro Stunt Scooter (4.5 kg, dynamic Toolgun prop).

Extruded box deck, angled downtube neck, tall T-bar chromoly handlebar with rubber
grips, hollow rear fender brake, and twin 110 mm 12-gon spoked core wheels seated
at Z = 0. Carries foot_l / foot_r and hand_l / hand_r IK contactDots.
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

L, W, H = 700, 360, 860
DECK = ("aluminium", "#16a89b")
BARS = ("chrome", "#d4dce4")
GRIPS = ("rubber", "#1d232b")
WHEEL = ("plastic", "#d85a2a")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 4.5},
    "colliderMode": "box",
    "root_extras": {
        "propRole": "scooter",
        "socketType": "floor",
        "contactDots": [
            {"role": "foot_l", "pos": [-0.08, 0.08, 0.0]},
            {"role": "foot_r", "pos": [0.12, 0.08, 0.0]},
            {"role": "hand_l", "pos": [-0.24, 0.84, -0.15]},
            {"role": "hand_r", "pos": [-0.24, 0.84, 0.15]},
        ],
    },
}


def build():
    # Extruded aluminum deck (x in [-220, 260], width 120, z in [50, 82]) + rear brake fender
    body = s3d.at(s3d.box("body", 480, 120, 32), x=20, z=50)
    fender = s3d.at(s3d.box("fender", 80, 50, 48), x=230, z=82)
    neck = s3d.at(s3d.box("neck", 90, 48, 120), x=-210, z=70)
    body = s3d.join(body, fender, neck)
    s3d.material(body, *DECK)

    # Vertical stem + T-bar crossbar (z up to 860, width W = 360)
    stem = s3d.at(s3d.box("t_bar", 38, 38, 810), x=-245, z=30)
    cross = s3d.at(s3d.box("crossbar", 36, 220, 36), x=-245, z=H - 36)
    fork_f = s3d.at(s3d.box("fork_f", 44, 48, 80), x=-295, z=30)
    fork_r = s3d.at(s3d.box("fork_r", 44, 48, 56), x=295, z=30)
    bars = s3d.join(stem, cross, fork_f, fork_r)
    s3d.material(bars, *BARS)

    # Left & right rubber grips spanning out to exact y = +/-180 (W = 360) and top z = 860
    grip_l = s3d.at(s3d.box("grips", 44, 110, 44), x=-245, y=-W / 2 + 55, z=H - 44)
    grip_r = s3d.at(s3d.box("grip_r", 44, 110, 44), x=-245, y=W / 2 - 55, z=H - 44)
    grips = s3d.join(grip_l, grip_r)
    s3d.material(grips, *GRIPS)

    # Twin 110 mm wheels at x = +/-295 (outer span [-350, +350] = 700 mm, floor z = 0)
    w_front = s3d.at(s3d.extrude("wheels", s3d.polygon(12, 110), 28),
                     rx=-90, x=-295, y=-14, z=55)
    w_rear = s3d.at(s3d.extrude("w_rear", s3d.polygon(12, 110), 28),
                    rx=-90, x=295, y=-14, z=55)
    wheels = s3d.join(w_front, w_rear)
    s3d.material(wheels, *WHEEL)

    return s3d.assembly("prop_scooter", body, bars, grips, wheels)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_scooter.glb")
