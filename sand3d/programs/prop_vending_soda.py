"""prop_vending_soda — Moonstreet soda machine (950 x 850 x 1950, 140 kg).

Joined chassis "body" (pastel pink painted metal) with a display window, dispenser
recess and header slot cut through the front. Cyan and magenta drink panels glow
in their own nodes; the window carries recessed glass. No joints.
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

W, D, H = 950, 850, 1950
Y = D / 2                                             # 425, front face at -425
PINK = ("painted_metal", "#f3c9d8")
GLASS = ("glass", "#eef7f2")


PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 140.0},
    "root_extras": {
        "propRole": "vending_soda",
        "socketType": "floor",
        "contactDots": [
            {"role": "hand_r", "pos": [0.0, -0.625, 0.39]},
            {"role": "foot_l", "pos": [-0.16, -0.975, 0.53]},
            {"role": "foot_r", "pos": [0.16, -0.975, 0.53]},
        ],
    },
}


def build():
    body = s3d.box("body", W, D, H)                   # z 0..1950, front at -425
    # display window: 360 wide, 100 deep, z 600..1300
    body = s3d.cut(body, s3d.at(s3d.box("window_cut", 360, 100, 700),
                                  y=-385, z=950))
    # dispenser recess: 560 wide, 80 deep, z 200..500
    body = s3d.cut(body, s3d.at(s3d.box("disp_cut", 560, 80, 300),
                                  y=-405, z=350))
    # header slot: 870 wide, 70 deep, z 1560..1830
    body = s3d.cut(body, s3d.at(s3d.box("header_cut", 870, 70, 270),
                                  y=-410, z=1695))
    body = s3d.chamfer(body, 25)
    body = s3d.material(body, *PINK)

    # cyan: dispenser strip + tall left drink panel
    cyan = s3d.at(s3d.box("cyan_disp", 540, 30, 280), y=-400, z=210)
    cyan = s3d.join(cyan, s3d.at(s3d.box("cyan_panel", 160, 24, 900),
                                 x=-280, y=-403, z=550))
    s3d.material(cyan, "plastic", color="#22d3ee", emission=1.6)

    # magenta: tall right drink panel + header band
    magenta = s3d.at(s3d.box("magenta_panel", 160, 24, 900),
                     x=280, y=-403, z=550)
    magenta = s3d.join(magenta, s3d.at(s3d.box("magenta_header", 850, 24, 250),
                                       y=-407, z=1570))
    s3d.material(magenta, "plastic", color="#e84393", emission=1.6)

    # window glass recessed behind the frame line
    pane = s3d.at(s3d.box("window_glass", 340, 12, 680), y=-380, z=610)
    s3d.material(pane, *GLASS, opacity=0.25)

    return s3d.assembly("prop_vending_soda", body, cyan, magenta, pane)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_vending_soda.glb")
