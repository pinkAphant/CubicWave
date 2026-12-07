"""prop_diner_booth — two-tone turquoise/cream vinyl bench (1500 x 950 x 1000, 52 kg).

Joined cushion body "body" (turquoise vinyl: seat + backrest, chamfered) over a
cream kick-recessed plinth node. butt / foot_l / foot_r IK dots on the seat and
the standing spot. No joints.
"""
import json

import sand3d as s3d
from sand3d import materials as _smat

# --- exporter compatibility (see swarm report): look() pops "kind" but
# export_khr._density() reads it back — restore it in memory only.
if not getattr(_smat.look, "_kind_patch", False):
    _orig_look = _smat.look
    def _look_with_kind(tag):
        values = _orig_look(tag)
        if tag is not None and "kind" not in values:
            values["kind"] = json.loads(tag).get("kind")
        return values
    _look_with_kind._kind_patch = True
    _smat.look = _look_with_kind

W, D, H = 1500, 950, 1000
TURQ = ("leather", "#2fb3a3")
CREAM = ("painted_metal", "#f0e9d8")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 52.0},
    "root_extras": {
        "propRole": "diner_booth",
        "socketType": "floor",
        "contactDots": [
            {"role": "butt", "pos": [0.0, -0.195, 0.22]},
            {"role": "foot_l", "pos": [-0.18, -0.675, 0.6]},
            {"role": "foot_r", "pos": [0.18, -0.675, 0.6]},
        ],
    },
}


def build():
    # cream plinth with kick recess (z 0..350)
    plinth = s3d.box("plinth_cream", W, 550, 350)
    plinth = s3d.at(plinth, y=-200, z=0)
    plinth = s3d.cut(plinth, s3d.at(s3d.box("kick_cut", 1380, 470, 120), y=-200, z=0))
    s3d.material(plinth, *CREAM)

    # turquoise cushions: seat (z 350..470) + backrest (z 470..1000)
    seat = s3d.chamfer(s3d.box("body", W, 550, 120), 25)
    seat = s3d.at(seat, y=-200, z=350)
    back = s3d.chamfer(s3d.box("backrest", W, 200, 530), 25)
    back = s3d.at(back, y=375, z=470)
    body = s3d.join(seat, back)
    s3d.material(body, *TURQ)

    return s3d.assembly("prop_diner_booth", body, plinth)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_diner_booth.glb")
