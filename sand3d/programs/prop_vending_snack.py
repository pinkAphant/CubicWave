"""prop_vending_snack — Moonstreet bodega snack machine (950 x 850 x 1950, 130 kg).

Joined chassis "body" (mint pastel painted metal) with the glass bay, the pickup
opening and the header slot cut clean through the front; lit shelves glow inside
the bay and the bottom pickup flap is a real revolute X leaf (0..60 deg) hinged at
the body's front-bottom edge, falling open toward the customer.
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
MINT = ("painted_metal", "#bfe3d2")
GLASS = ("glass", "#eef7f2")


PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 130.0, "pickup_flap": 4.0},
    "root_extras": {
        "propRole": "vending_snack",
        "socketType": "floor",
        "contactDots": [
            {"role": "hand_r", "pos": [0.12, -0.695, 0.405]},
            {"role": "foot_l", "pos": [-0.16, -0.975, 0.53]},
            {"role": "foot_r", "pos": [0.16, -0.975, 0.53]},
        ],
    },
}


def build():
    body = s3d.box("body", W, D, H)                   # z 0..1950, front at -425
    # glass bay recess: 850 wide, 120 deep, z 500..1650
    body = s3d.cut(body, s3d.at(s3d.box("bay_cut", 850, 120, 1150),
                                  y=-385, z=1075))
    # pickup opening: 850 wide, 100 deep, z 60..480
    body = s3d.cut(body, s3d.at(s3d.box("flap_cut", 850, 100, 420),
                                  y=-395, z=270))
    # header slot: 870 wide, 70 deep, z 1700..1880
    body = s3d.cut(body, s3d.at(s3d.box("header_cut", 870, 70, 180),
                                  y=-410, z=1790))
    body = s3d.chamfer(body, 25)
    body = s3d.material(body, *MINT)

    # glass pane recessed in the bay
    pane = s3d.at(s3d.box("glass_front", 830, 12, 1130), y=-380, z=510)
    s3d.material(pane, *GLASS, opacity=0.25)

    # four lit shelves against the bay's back wall (bay back at y=-345)
    shelves = None
    for z in (700, 980, 1260, 1540):
        sh = s3d.at(s3d.box("shelf_glow", 830, 70, 26), y=-380, z=z - 13)
        shelves = sh if shelves is None else s3d.join(shelves, sh)
    s3d.material(shelves, "plastic", color="#fff3d6", emission=1.2)

    # header sign band glowing in its slot
    header = s3d.at(s3d.box("header_glow", 850, 24, 160), y=-407, z=1710)
    s3d.material(header, "plastic", color="#ff2d95", emission=1.6)

    # pickup flap: closed inside the pickup opening (z 100..460), hinged on the
    # body's front-bottom edge (bbox -Y -Z); +X swings it forward-down, open
    flap = s3d.at(s3d.box("flap", 830, 30, 360), y=-390, z=100)
    flap = s3d.join(flap, s3d.at(s3d.box("flap_handle", 200, 40, 40),
                                 y=-405, z=280))
    s3d.material(flap, "painted_metal", color="#e8e2d0")
    s3d.joint("pickup_flap", flap, on=s3d.bbox(body, "-Y-Z"), axis="+X", range=(0, 60))

    return s3d.assembly("prop_vending_snack", body, pane, shelves, header, flap)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_vending_snack.glb")
