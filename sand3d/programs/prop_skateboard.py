"""prop_skateboard — 800 x 210 x 130 Street Skateboard (3.5 kg, dynamic Toolgun prop).

Built to the Low-Poly Ride Lab contract inside sand3d: 2-facet kicked maple deck
with dark grip tape top, crimson/cyan underside graphic panel, twin cast aluminum
trucks (baseplate + hanger + axle), and four 12-gon urethane wheels seated cleanly
at Z = 0. Carries foot_l / foot_r IK contactDots.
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

L, W, H = 800, 210, 130
GRIP = ("rubber", "#1c2026")
MAPLE = ("oak", "#d85a2a")
TRUCK = ("aluminium", "#c4ccd4")
WHEEL = ("plastic", "#f4f0e0")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 3.5},
    "colliderMode": "box",
    "root_extras": {
        "propRole": "skateboard",
        "socketType": "floor",
        "contactDots": [
            {"role": "foot_l", "pos": [-0.20, 0.10, 0.0]},
            {"role": "foot_r", "pos": [0.20, 0.10, 0.0]},
        ],
    },
}


def _deck_profile():
    # (x, z) profile extruded along Y by W = 210 mm, then rx=90 so X in [-400, 400], Y in [-105, 105], Z in [78, 130]
    return [
        (-260, 78),
        (-340, 96),
        (-400, 116),
        (-400, 130),
        (-340, 110),
        (-260, 92),
        (260, 92),
        (340, 110),
        (400, 130),
        (400, 116),
        (340, 96),
        (260, 78),
    ]


def build():
    body = s3d.at(s3d.extrude("body", s3d.poly(_deck_profile()), W),
                  rx=90, y=W / 2)
    s3d.material(body, *GRIP)

    # Graphic belly rail under the flat midsection
    graphic = s3d.material(
        s3d.at(s3d.box("deck_graphic", 480, 180, 4), z=74),
        *MAPLE)

    # Trucks (baseplates + hangers + axles at x = +/-220)
    trucks = None
    for tx in (-220, 220):
        bp = s3d.at(s3d.box("baseplate", 70, 56, 12), x=tx, z=62)
        hanger = s3d.at(s3d.box("hanger", 28, 146, 34), x=tx, z=28)
        axle = s3d.at(s3d.box("axle", 14, W, 14), x=tx, z=21)
        part = s3d.join(bp, hanger, axle)
        trucks = part if trucks is None else s3d.join(trucks, part)
    s3d.material(trucks, *TRUCK)

    # Four 12-gon wheels (diameter 56 mm, width 36 mm, base at Z = 0 -> top at Z = 56)
    wheels = None
    for tx in (-220, 220):
        for wy in (-W / 2, W / 2 - 36):
            w = s3d.at(s3d.extrude("wheel", s3d.polygon(12, 56), 36),
                       rx=-90, x=tx, y=wy, z=28)
            wheels = w if wheels is None else s3d.join(wheels, w)
    s3d.material(wheels, *WHEEL)

    return s3d.assembly("prop_skateboard", body, graphic, trucks, wheels)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_skateboard.glb")
