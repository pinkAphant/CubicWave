"""prop_cafe_table — Ocean Drive cafe table (900 x 900 x 750, 20 kg).

Fluted 12-gon chrome column on a domed chrome foot, joined as "body"; the pastel
mint top is its own glossy node. No joints.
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

W, D, H = 900, 900, 750

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 20.0},
    "root_extras": {
        "propRole": "cafe_table",
        "socketType": "floor",
        "contactDots": [
            {"role": "foot_l", "pos": [-0.14, -0.35, 0.56]},
            {"role": "foot_r", "pos": [0.14, -0.35, 0.56]},
        ],
    },
}


def build():
    foot = s3d.dome("body", 420, 80)                  # z 0..80
    column = s3d.extrude("column", s3d.polygon(12, 160), 580)
    column = s3d.at(column, z=80)                     # z 80..660
    collar = s3d.at(s3d.cylinder("collar", 300, 40), z=660)   # 660..700
    body = s3d.join(foot, column, collar)
    s3d.material(body, "chrome")

    top = s3d.chamfer(s3d.box("tabletop_pastel", W, D, 50), 20)
    top = s3d.at(top, z=700)                          # z 700..750
    s3d.material(top, "glossy_plastic", color="#7fd4c1")

    return s3d.assembly("prop_cafe_table", body, top)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_cafe_table.glb")
