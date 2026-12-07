"""prop_vending_cooler — 2AM bodega glass drink fridge (900 x 750 x 2000, 115 kg).

Joined chassis "body" (white painted metal) hollowed by a front-open cavity cut;
the interior back wall glows and chrome shelves ride inside the cavity. The glass
door is a real revolute Z leaf (0..100 deg) hinged on the body's front-left corner,
swinging out toward the customer.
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

W, D, H = 900, 750, 2000
X, Y = W / 2, D / 2                                   # 450, 375
WHITE = ("painted_metal", "#eef0ea")
GLASS = ("glass", "#eaf6f4")


PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 115.0, "glass_door": 18.0},
    "root_extras": {
        "propRole": "vending_cooler",
        "socketType": "floor",
        "contactDots": [
            {"role": "hand_r", "pos": [0.35, 0.05, 0.365]},
            {"role": "foot_l", "pos": [-0.15, -1.0, 0.49]},
            {"role": "foot_r", "pos": [0.15, -1.0, 0.49]},
        ],
    },
}


def build():
    body = s3d.box("body", W, D, H)                   # z 0..2000, front at -375
    # interior cavity, open at the front: x +/-380, y -395..375, z 120..1880
    body = s3d.cut(body, s3d.at(s3d.box("cavity", 760, 770, 1760),
                                  y=-10, z=1000))
    body = s3d.chamfer(body, 20)
    body = s3d.material(body, *WHITE)

    # glowing interior back wall (cavity back face at y=315)
    glow = s3d.at(s3d.box("interior_glow", 740, 24, 1700), y=290, z=140)
    s3d.material(glow, "plastic", color="#eaf6ff", emission=1.0)

    # four chrome shelves across the cavity
    shelves = None
    for z in (500, 850, 1200, 1550):
        sh = s3d.at(s3d.box("cooler_shelf", 740, 600, 20), y=-60, z=z)
        shelves = sh if shelves is None else s3d.join(shelves, sh)
    s3d.material(shelves, "chrome")

    # glass door leaf: frame + pane, all glass, 10 mm inside the cavity mouth
    door = s3d.at(s3d.box("door_stile_l", 60, 24, 1740), x=-340, y=-353, z=130)
    door = s3d.join(door, s3d.at(s3d.box("door_stile_r", 60, 24, 1740),
                                 x=340, y=-353, z=130))
    door = s3d.join(door, s3d.at(s3d.box("door_rail_b", 740, 24, 60),
                                 y=-353, z=130))
    door = s3d.join(door, s3d.at(s3d.box("door_rail_t", 740, 24, 60),
                                 y=-353, z=1810))
    door = s3d.join(door, s3d.at(s3d.box("door_pane", 620, 12, 1620),
                                 y=-353, z=190))
    s3d.material(door, *GLASS, opacity=0.25)
    # hinge on the body's front-left corner (bbox -Y -X), -Z sweeps it forward
    s3d.joint("glass_door", door, on=s3d.bbox(body, "-Y-X"), axis="-Z", range=(0, 100))

    return s3d.assembly("prop_vending_cooler", body, glow, shelves, door)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_vending_cooler.glb")
