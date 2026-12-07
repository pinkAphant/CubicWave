"""prop_display_rack — 4-tier bodega snack gondola (1200 x 500 x 1500, 30 kg).

Joined chassis "body" (cream painted metal): kick-recessed base, tall back panel,
four flat shelves. Chrome price rails clip on each shelf lip as their own node.
No joints.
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

W, D, H = 1200, 500, 1500
Y = D / 2                                             # 250
CREAM = ("painted_metal", "#f0e9d8")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 30.0},
    "root_extras": {
        "propRole": "display_rack",
        "socketType": "floor",
        "contactDots": [
            {"role": "foot_l", "pos": [-0.18, -0.75, 0.4]},
            {"role": "foot_r", "pos": [0.18, -0.75, 0.4]},
        ],
    },
}


def build():
    body = s3d.box("body", W, D, 120)
    body = s3d.at(body, z=0)                          # z 0..120
    body = s3d.cut(body, s3d.at(s3d.box("kick_cut", 1080, 420, 120), z=0))
    back = s3d.at(s3d.box("back_panel", W, 40, 1380), y=200, z=120)  # 120..1500
    body = s3d.join(body, back)
    for z in (320, 620, 920, 1220):                   # shelf bases, 40 thick
        shelf = s3d.at(s3d.box("shelf", W, 420, 40), y=-20, z=z)
        body = s3d.join(body, shelf)
    s3d.material(body, *CREAM)

    # chrome price rails on the front lip of every shelf
    rails = None
    for z in (320, 620, 920, 1220):
        rail = s3d.at(s3d.box("price_rail", W, 30, 56), y=-235, z=z + 18)
        rails = rail if rails is None else s3d.join(rails, rail)
    s3d.material(rails, "chrome")

    return s3d.assembly("prop_display_rack", body, rails)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_display_rack.glb")
