"""gas_pump_twin — 1200 x 650 x 2100 Twin Roadside Petrol Dispenser (gas-pump-twin.glb).

Longline highway fuel pump: concrete island base plinth, crimson/chalk dual-hose
pump cabinet with recessed nozzle holsters, backlit price/liter meter display, and
an illuminated circular top globe sign.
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

W, D, H = 1200, 650, 2100
CRIMSON = ("painted_metal", "#b81d24")
CHALK = ("painted_metal", "#f0efe8")
SLATE = ("painted_metal", "#23282d")
SCREEN = ("plastic", "#ffe7b3")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 135.0},
    "colliderMode": "box",
    "no_collider": ["meter_screen", "globe_sign"],
    "root_extras": {
        "propRole": "gas_pump_twin",
        "socketType": "floor",
        "contactDots": [
            {"role": "hand_l", "pos": [-0.35, 1.15, 0.34]},
            {"role": "hand_r", "pos": [0.35, 1.15, 0.34]},
        ],
    },
}


def build():
    plinth = s3d.chamfer(s3d.box("body", W, D, 140), 16)
    cabinet = s3d.chamfer(s3d.at(s3d.box("cabinet", 1040, 520, 1480), z=140), 20)
    cabinet = s3d.cut(
        cabinet,
        s3d.at(s3d.box("meter_bay", 780, 560, 380), z=1060),
        s3d.at(s3d.box("holster_l", 90, 240, 420), x=-500, z=560),
        s3d.at(s3d.box("holster_r", 90, 240, 420), x=500, z=560),
    )
    neck = s3d.at(s3d.box("globe_neck", 220, 160, 120), z=1620)
    body = s3d.join(plinth, cabinet, neck)
    s3d.material(body, *CRIMSON)

    trim = s3d.material(
        s3d.at(s3d.box("bumper_trim", 1120, 580, 360), z=140),
        *SLATE)

    screen = s3d.material(
        s3d.at(s3d.box("meter_screen", 740, 440, 340), z=1080),
        *SCREEN, emission=1.4)

    globe = s3d.material(
        s3d.at(s3d.extrude("globe_sign", s3d.polygon(12, 360), 180),
               rx=90, y=90, z=1920),
        *CHALK, emission=1.6)

    return s3d.assembly("gas_pump_twin", body, trim, screen, globe)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/gas-pump-twin.glb")
