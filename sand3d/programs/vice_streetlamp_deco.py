"""vice_streetlamp_deco — Ocean Drive street lamp (450 x 450 x 4000, 90 kg).

Stepped deco base, octagonal column with collar rings and a two-tier cap, all
cream painted metal joined as "body"; twin sodium heads glow amber at the top
under small finials that land the piece at exactly 4000. No joints.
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

W, D, H = 450, 450, 4000
CREAM = ("painted_metal", "#f0e9d8")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 90.0},
    "root_extras": {
        "propRole": "streetlamp_deco",
        "socketType": "floor",
        "contactDots": [
            {"role": "foot_l", "pos": [-0.12, -2.0, 0.33]},
            {"role": "foot_r", "pos": [0.12, -2.0, 0.33]},
        ],
    },
}


def build():
    body = s3d.chamfer(s3d.box("body", 450, 450, 90), 15)         # z 0..90
    body = s3d.join(body, s3d.at(s3d.chamfer(s3d.box("base_tier", 380, 380, 90), 15),
                                 z=90))                           # 90..180
    body = s3d.join(body, s3d.at(s3d.chamfer(s3d.box("base_tier", 310, 310, 90), 15),
                                 z=180))                          # 180..270
    column = s3d.extrude("column", s3d.polygon(8, 230), 3430)
    body = s3d.join(body, s3d.at(column, z=270))                  # 270..3700
    for z in (1000, 2200, 3300):
        body = s3d.join(body, s3d.at(s3d.tube("collar", 280, 240, 40), z=z))
    body = s3d.join(body, s3d.at(s3d.chamfer(s3d.box("cap", 300, 300, 60), 15),
                                 z=3700))                         # 3700..3760
    body = s3d.join(body, s3d.at(s3d.chamfer(s3d.box("cap", 240, 240, 50), 15),
                                 z=3760))                         # 3760..3810
    for x in (-115, 115):                              # finials close the 4000 top
        body = s3d.join(body, s3d.at(s3d.dome("finial", 60, 20), x=x, z=3980))
    s3d.material(body, *CREAM)

    # twin sodium heads: horizontal glowing cylinders under the finials
    heads = s3d.at(s3d.cylinder("head", 170, 200), rx=90, x=-115, y=100, z=3895)
    heads = s3d.join(heads, s3d.at(s3d.cylinder("head", 170, 200),
                                   rx=90, x=115, y=100, z=3895))
    s3d.material(heads, "plastic", color="#ffb14e", emission=2.0)

    return s3d.assembly("vice_streetlamp_deco", body, heads)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/vice_streetlamp_deco.glb")
