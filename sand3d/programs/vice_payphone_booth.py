"""vice_payphone_booth — street corner phone hood (700 x 700 x 2150, 65 kg).

Aluminium hood "body": full-height back panel, sloped roof, two side fins. Dark
header panel carries glowing PHONE letters proud of its front face; the handset
and keypad ride as their own dark node. No joints.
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

W, D, H = 700, 700, 2150

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 65.0},
    "root_extras": {
        "propRole": "payphone_booth",
        "socketType": "floor",
        "contactDots": [
            {"role": "hand_r", "pos": [0.1, 0.165, 0.23]},
            {"role": "foot_l", "pos": [-0.14, -1.075, 0.43]},
            {"role": "foot_r", "pos": [0.14, -1.075, 0.43]},
        ],
    },
}


def build():
    back = s3d.box("body", W, 60, H)                  # y 290..350
    back = s3d.at(back, y=320, z=0)
    roof = s3d.extrude("roof", s3d.poly([(0, 0), (700, 100), (700, 200), (0, 90)]), 700)
    roof = s3d.at(roof, rx=90, rz=90, x=-350, y=-350, z=1950)   # z 1950..2150
    body = s3d.join(back, roof)
    for x in (-320, 320):                              # side fins, z 0..1900
        body = s3d.join(body, s3d.at(s3d.box("side_fin", 60, 640, 1900),
                                     x=x, y=-30, z=0))
    s3d.material(body, "aluminium")

    header = s3d.box("header_panel", 640, 70, 280)     # y 220..290, z 1660..1940
    header = s3d.at(header, y=255, z=1660)
    s3d.material(header, "painted_metal", color="#22262a")

    letters = s3d.extrude("phone_letters", s3d.text("PHONE", 170), 25)
    letters = s3d.at(letters, rx=90, x=0, y=220, z=1800)         # y 195..220
    s3d.material(letters, "plastic", color="#f5f2e8", emission=2.0)

    # handset on its hook + keypad, one dark node
    handset = s3d.at(s3d.box("handset_bar", 260, 70, 60), y=230, z=1210)
    for x in (-130, 130):
        cup = s3d.at(s3d.cylinder("handset_cup", 100, 80), rx=90, x=x, y=230, z=1240)
        handset = s3d.join(handset, cup)
    handset = s3d.join(handset, s3d.at(s3d.box("keypad", 160, 30, 200),
                                       y=270, z=900))
    s3d.material(handset, "plastic", color="#1c1f22")

    return s3d.assembly("vice_payphone_booth", body, header, letters, handset)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/vice_payphone_booth.glb")
