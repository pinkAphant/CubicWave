"""prop_service_counter — curved chrome speedline diner bar (1500 x 700 x 1050, 60 kg).

The footprint's front edge is a real arc bulging 100 mm forward at centre (the
speedline), extruded into a chrome carcass with a kick recess; the pastel pink
countertop is its own glossy node. No joints.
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

W, D, H = 1500, 700, 1050
# arc through (+/-750, -250) and (0, -350): centre (0, 2512.5), r 2862.5
ARC_C, ARC_R = 2512.5, 2862.5
import math
_A0 = math.degrees(math.atan2(ARC_C + 250, 750))      # 74.848 -> endpoint angles
FOOTPRINT = lambda: s3d.poly([(-750, 350), (750, 350), (750, -250),
                              s3d.arc((0, ARC_C), ARC_R, -_A0, -180 + _A0),
                              (-750, -250)])

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 60.0},
    "root_extras": {
        "propRole": "service_counter",
        "socketType": "floor",
        "contactDots": [
            {"role": "hand_r", "pos": [0.3, 0.525, 0.3]},
            {"role": "foot_l", "pos": [-0.25, -0.475, 0.46]},
            {"role": "foot_r", "pos": [0.25, -0.475, 0.46]},
        ],
    },
}


def build():
    carcass = s3d.extrude("body", FOOTPRINT(), 950)   # z 0..950
    carcass = s3d.cut(carcass, s3d.at(s3d.box("kick_cut", 1380, 620, 120),
                                      y=-20, z=0))
    body = s3d.material(carcass, "brushed_steel")

    top = s3d.extrude("countertop_pastel", FOOTPRINT(), 100)
    top = s3d.at(top, z=950)                          # z 950..1050
    s3d.material(top, "glossy_plastic", color="#f3c9d8")

    return s3d.assembly("prop_service_counter", body, top)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_service_counter.glb")
