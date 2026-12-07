"""vice_palm_planter — deco palm (1000 x 1000 x 3800, 160 kg).

Octagonal concrete planter "body" (vertex-to-X so the bbox is 1000 x 1000) with a
cut cavity and a soil disc; a curved segmented trunk of 7 tapered cones and 7
fronds (3 steep, 4 drooping, drawn in the rise plane so the crown tops out at
exactly 3800). No joints.
"""
import json
import math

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

W, D, H = 1000, 1000, 3800
ROOT_X, ROOT_Z = 178, 3280                             # trunk top centre

FROND_UP = lambda: s3d.poly([(0, -20), (60, 160), (110, 340), (150, 520),
                             (100, 330), (40, 150)])
FROND_DROOP = lambda: s3d.poly([(0, -20), (80, 30), (160, 10), (240, -60),
                                (170, -15), (90, 5)])

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 160.0},
    "root_extras": {
        "propRole": "palm_planter",
        "socketType": "floor",
        "contactDots": [
            {"role": "foot_l", "pos": [-0.26, -0.4, 0.62]},
            {"role": "foot_r", "pos": [0.26, -0.4, 0.62]},
        ],
    },
}


def build():
    planter = s3d.extrude("body", s3d.polygon(8, 1000), 800)      # z 0..800
    planter = s3d.cut(planter, s3d.at(s3d.extrude("cavity_cut", s3d.polygon(8, 820), 600),
                                      z=250))                     # 250..850 through
    body = s3d.material(planter, "concrete", color="#b8b2a6")

    soil = s3d.extrude("soil", s3d.polygon(8, 800), 360)
    soil = s3d.at(soil, z=250)                                    # 250..610
    s3d.material(soil, "plastic", color="#3a2e22")

    # curved trunk: 7 tapered cones, x offset following a rising quadratic
    cones = ((200, 170, 600, 0), (170, 145, 980, 8), (145, 122, 1360, 26),
             (122, 102, 1740, 52), (102, 85, 2120, 86), (85, 71, 2500, 128),
             (71, 60, 2880, 178))
    trunk = None
    for d, d2, z0, x in cones:
        seg = s3d.at(s3d.cone("trunk_seg", d, 400, d2), x=x, z=z0)
        trunk = seg if trunk is None else s3d.join(trunk, seg)
    s3d.material(trunk, "leather", color="#6b4a32")

    # 7 fronds: 3 steep (tips crown at exactly 3800) + 4 drooping
    fronds = None
    for i in range(7):
        a = i * 360 / 7
        prof = FROND_UP() if i % 3 == 0 else FROND_DROOP()
        leaf = s3d.extrude("frond", prof, 24, both=True)          # y -12..12
        leaf = s3d.at(leaf, rx=90, rz=a, x=ROOT_X, z=ROOT_Z)
        fronds = leaf if fronds is None else s3d.join(fronds, leaf)
    s3d.material(fronds, "plastic", color="#2e8b57")

    return s3d.assembly("vice_palm_planter", body, soil, trunk, fronds)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/vice_palm_planter.glb")
