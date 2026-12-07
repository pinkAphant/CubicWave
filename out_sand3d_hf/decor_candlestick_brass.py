"""decor_candlestick_brass — Classic turned brass (#D9AC4C) chamber candlestick holder (134 x 114 x 310 mm, 12-gon).

Wide dished saucer drip pan at z=0 with side thumb ring handle, turned candlestick cup holding a tall chunky crimson
matte plastic (#C6332D) taper candle (28 mm dia x 210 mm), and a glowing warm amber light (#FFD052) flame cone.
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

W, D, H = 134, 114, 310
BRASS = ("brass", "#D9AC4C")
CANDLE = ("plastic", "#C6332D")
GLOW = ("light", "#FFD052")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 1.6},
    "colliderMode": "box",
    "no_collider": ["candle_glow"],
    "root_extras": {
        "propRole": "decor_candlestick_brass",
        "socketType": "chamber_wall",
        "contactDots": [],
    },
}


def build():
    # Wide 12-gon turned brass saucer cup at y = -57, z = 0
    # Extruded along +Z starting at z = 0 so the flat top sits at z = 108 mm
    saucer = s3d.at(s3d.extrude("body", s3d.polygon(12, 114), 108), y=-57, z=0)
    handle = s3d.at(s3d.box("handle", 32, 24, 24), x=32, y=-91, z=0)
    body = s3d.join(saucer, handle)
    s3d.material(body, *BRASS)

    # Tall chunky crimson matte plastic taper candle (28 mm dia x 210 mm) sitting in the turned cup
    candle = s3d.at(s3d.extrude("candle", s3d.polygon(12, 28), 210), y=-67, z=108)
    s3d.material(candle, *CANDLE)

    # Glowing warm amber light cone on the candle flame tip
    flame = s3d.at(s3d.extrude("candle_glow", s3d.polygon(12, 24), 44), y=-67, z=318)
    s3d.material(flame, *GLOW, emission=2.0)

    return s3d.assembly("decor_candlestick_brass", body, candle, flame)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/decor_candlestick_brass.glb")
