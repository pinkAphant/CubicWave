"""vice_neon_blade_sign — projecting deco hotel sign (200 x 1200 x 1600, 28 kg).

Cream board "body" (140 slab) with rear wall-mount arms; the neon border tubes run
as flush channels a hair inside both faces (so the 200 projection stays exact) and
"HOTEL" letters stand proud front and back, glowing gold. Wall socket, no IK dots.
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

W, D, H = 200, 1200, 1600
WORD = "HOTEL"
LETTER_Z = (1330, 1065, 800, 535, 270)

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 28.0},
    "root_extras": {
        "propRole": "neon_blade_sign",
        "socketType": "wall",
        "contactDots": [],
    },
}


def build():
    board = s3d.chamfer(s3d.box("body", 140, D, H), 25)   # x -70..70
    arms = s3d.at(s3d.box("mount_arm", 120, 150, 80), y=525, z=200)   # y 450..600
    arms = s3d.join(arms, s3d.at(s3d.box("mount_arm", 120, 150, 80),
                                 y=525, z=1320))
    body = s3d.join(board, arms)
    s3d.material(body, "painted_metal", color="#f0e9d8")

    # HOTEL stacked front and back, proud of the faces (x -100..-70 / 70..100)
    letters = None
    for face_x in (-70, 100):
        for ch, z in zip(WORD, LETTER_Z):
            lt = s3d.extrude("letter", s3d.text(ch, 230), 30)
            lt = s3d.at(lt, rx=90, rz=-90, x=face_x, z=z)
            letters = lt if letters is None else s3d.join(letters, lt)
    s3d.material(letters, "plastic", color="#f5c542", emission=1.6)

    # neon border channels, flush inside both faces
    border = s3d.wire("border_pink",
                      [(-78, -570, 20), (-78, 570, 20), (-78, 570, 1580),
                       (-78, -570, 1580)], 36, closed=True)
    border = s3d.join(border, s3d.wire("border_pink",
                       [(78, -570, 20), (78, 570, 20), (78, 570, 1580),
                        (78, -570, 1580)], 36, closed=True))
    s3d.material(border, "plastic", color="#ff2d95", emission=1.8)

    return s3d.assembly("vice_neon_blade_sign", body, letters, border)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/vice_neon_blade_sign.glb")
