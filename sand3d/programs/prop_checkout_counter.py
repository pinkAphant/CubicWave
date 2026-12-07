"""prop_checkout_counter — bodega checkout (1500 x 700 x 950, 55 kg).

Joined chassis "body" (pastel teal painted metal): kick-recessed plinth, carcass,
chamfered countertop. Retro cash register with chrome keys and drawer handle, plus
the wire impulse rack on the counter back, ride as their own material nodes.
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

W, D, H = 1500, 700, 950
Y = D / 2                                             # 350
TEAL = ("painted_metal", "#9fd8c6")


PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 55.0},
    "root_extras": {
        "propRole": "checkout_counter",
        "socketType": "floor",
        "contactDots": [
            {"role": "hand_r", "pos": [0.3, 0.395, 0.3]},
            {"role": "foot_l", "pos": [-0.25, -0.475, 0.5]},
            {"role": "foot_r", "pos": [0.25, -0.475, 0.5]},
        ],
    },
}


def build():
    body = s3d.box("body", W, D, 100)
    body = s3d.at(body, z=0)                          # z 0..100
    body = s3d.cut(body, s3d.at(s3d.box("kick_cut", 1380, 580, 100), z=0))
    carcass = s3d.box("carcass", W, D, 700)
    carcass = s3d.at(carcass, z=100)                  # z 100..800
    top = s3d.chamfer(s3d.box("countertop", W, D, 60), 20)
    top = s3d.at(top, z=800)                          # z 800..860
    body = s3d.join(body, carcass, top)
    s3d.material(body, *TEAL)

    # retro register: squat dark body + wedge top sloping down toward the user
    reg = s3d.at(s3d.box("register", 420, 420, 60), x=350, y=0, z=860)  # 860..920
    reg = s3d.join(reg, s3d.at(
        s3d.extrude("register_top",
                    s3d.poly([(0, 0), (420, 0), (420, 30), (0, 12)]), 400),
        rx=90, rz=90, x=150, y=-210, z=920))          # z 920..950
    reg = s3d.join(reg, s3d.at(s3d.box("drawer_handle", 180, 30, 26),
                               x=350, y=-200, z=877))
    s3d.material(reg, "painted_metal", color="#2b2d30")

    # chrome key row sunk into the register slope
    keys = None
    for kx in (-120, -60, 0, 60, 120):
        key = s3d.at(s3d.cylinder("key", 26, 13), x=350 + kx, y=-90, z=937)
        keys = key if keys is None else s3d.join(keys, key)
    s3d.material(keys, "chrome")

    # wire impulse rack on the counter back, left half (countertop at 860)
    rack = s3d.at(s3d.box("rack_upright_l", 16, 160, 90), x=-540, y=180, z=860)
    rack = s3d.join(rack, s3d.at(s3d.box("rack_upright_r", 16, 160, 90),
                                 x=-180, y=180, z=860))
    rack = s3d.join(rack, s3d.at(s3d.box("rack_shelf_a", 376, 160, 14),
                                 y=180, z=885))
    rack = s3d.join(rack, s3d.at(s3d.box("rack_shelf_b", 376, 160, 14),
                                 y=180, z=930))
    s3d.material(rack, "chrome")

    return s3d.assembly("prop_checkout_counter", body, reg, keys, rack)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_checkout_counter.glb")
