"""prop_log_chassis_3m — "Every Log Is A Car" 3.0m Felled Timber Log Chassis (3000 x 560 x 560 mm, 180 kg).

Horizontal 12-gon pine log along X (3000 mm long, 560 mm diameter/height, bark #5c4028,
exposed heartwood end-grain rings #d4a373 at x = +/-1500), with a carved flat top cockpit
saddle notch and two underside axle channels so players can bolt 4 wheels + a seat onto it.
Carries butt / foot_l / foot_r IK contactDots.
"""
import json

import sand3d as s3d
from sand3d import materials as _smat

if not getattr(_smat.look, "_kind_patch", False):
    _orig_look = _smat.look

    def _look_with_kind(tag):
        values = _orig_look(tag)
        if tag is not None and "kind" not in values:
            values["kind"] = json.loads(tag).get("kind")
        return values

    _look_with_kind._kind_patch = True
    _smat.look = _look_with_kind

L, W, H = 3000, 560, 560
BARK = ("pine", "#5c4028")
HEARTWOOD = ("pine", "#d4a373")
RING_DARK = ("oak", "#9c6b43")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 180.0},
    "colliderMode": "box",
    "root_extras": {
        "propRole": "log_chassis",
        "socketType": "floor",
        "contactDots": [
            {"role": "butt", "pos": [0.0, 0.42, 0.0]},
            {"role": "foot_l", "pos": [-0.35, 0.20, 0.30]},
            {"role": "foot_r", "pos": [0.35, 0.20, 0.30]},
        ],
    },
}


def build():
    # Main horizontal 12-gon bark log along X (x in [-1480, 1480], y in [-280, 280], z in [0, 560])
    body = s3d.at(
        s3d.extrude("body", s3d.polygon(12, 560), 2960),
        ry=90, x=-1480, y=0, z=280,
    )
    # Carved flat top cockpit saddle notch and two underside axle channels
    saddle_cut = s3d.at(s3d.box("saddle_cut", 1100, 620, 200), x=-120, y=0, z=410)
    axle_rear = s3d.at(s3d.box("axle_rear", 180, 620, 120), x=-960, y=0, z=-20)
    axle_front = s3d.at(s3d.box("axle_front", 180, 620, 120), x=960, y=0, z=-20)
    body = s3d.material(s3d.cut(body, saddle_cut, axle_rear, axle_front), *BARK)

    # Exposed heartwood end-grain discs at x = +/-1500 and carved cockpit floor plank
    end_l = s3d.at(
        s3d.extrude("heartwood", s3d.polygon(12, 500), 20),
        ry=90, x=-1500, y=0, z=280,
    )
    end_r = s3d.at(
        s3d.extrude("end_r", s3d.polygon(12, 500), 20),
        ry=90, x=1480, y=0, z=280,
    )
    cockpit_seat = s3d.at(s3d.box("cockpit_seat", 1080, 440, 24), x=-120, y=0, z=396)
    heartwood = s3d.material(s3d.join(end_l, end_r, cockpit_seat), *HEARTWOOD)

    # Inner growth-ring pith accents on both ends (inset inside [-1500, +1500])
    pith_l = s3d.at(
        s3d.extrude("growth_rings", s3d.polygon(12, 240), 6),
        ry=90, x=-1498, y=0, z=280,
    )
    pith_r = s3d.at(
        s3d.extrude("pith_r", s3d.polygon(12, 240), 6),
        ry=90, x=1492, y=0, z=280,
    )
    rings = s3d.material(s3d.join(pith_l, pith_r), *RING_DARK)

    return s3d.assembly("prop_log_chassis_3m", body, heartwood, rings)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_log_chassis_3m.glb")
