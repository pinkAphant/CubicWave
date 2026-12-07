"""neon_petro_sign — 1800 x 600 x 4500 Roadside Highway Gas Sign Pylon (neon-petro-sign.glb).

Tall roadside petrol beacon for Longline highway stops: stepped concrete anchor
footing, twin dark-steel H-columns, and a double-sided crimson/teal backlit price
marquee crowned by a 12-gon neon star/octane badge at z = 4500 mm.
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

W, D, H = 1800, 600, 4500
SLATE = ("painted_metal", "#23282d")
CRIMSON = ("painted_metal", "#b81d24")
NEON_CYAN = ("plastic", "#16a89b")
NEON_GOLD = ("plastic", "#ffb14e")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 210.0},
    "colliderMode": "box",
    "no_collider": ["price_board", "top_beacon"],
    "root_extras": {
        "propRole": "neon_petro_sign",
        "socketType": "floor",
        "contactDots": [],
    },
}


def build():
    base = s3d.chamfer(s3d.box("body", 1400, D, 320), 20)
    col_l = s3d.at(s3d.box("col_l", 180, 220, 3600), x=-520, z=320)
    col_r = s3d.at(s3d.box("col_r", 180, 220, 3600), x=520, z=320)
    frame = s3d.chamfer(s3d.at(s3d.box("sign_frame", W, 340, 1700), z=2200), 24)
    body = s3d.join(base, col_l, col_r, frame)
    s3d.material(body, *SLATE)

    header = s3d.material(
        s3d.at(s3d.box("crimson_header", W - 80, 380, 440), z=3400),
        *CRIMSON)

    price_board = s3d.material(
        s3d.at(s3d.box("price_board", W - 180, 380, 960), z=2320),
        *NEON_CYAN, emission=1.5)

    top_beacon = s3d.material(
        s3d.at(s3d.extrude("top_beacon", s3d.polygon(12, 600), 240),
               rx=90, y=120, z=4200),
        *NEON_GOLD, emission=2.0)

    return s3d.assembly("neon_petro_sign", body, header, price_board, top_beacon)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/neon-petro-sign.glb")
