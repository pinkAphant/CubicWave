"""vice_dumpster_hinged — alley steel dumpster (1600 x 1100 x 1250, 145 kg).

Steel tub "body": kick plinth with two fork-slot cuts, four walls, vertical ribs
on every face (30 proud, inside the footprint). Two ribbed steel lids hang on real
revolute X joints (0..135 deg) on the top-rear edge line, flipping up and back.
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

W, D, H = 1600, 1100, 1250
TUB_Z0, TUB_Z1 = 150, 1190                             # walls span
STEEL = ("steel", "#8f949a")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 145.0, "lid_left": 22.0, "lid_right": 22.0},
    "root_extras": {
        "propRole": "dumpster_hinged",
        "socketType": "floor",
        "contactDots": [
            {"role": "hand_l", "pos": [-0.2, 0.615, 0.54]},
            {"role": "hand_r", "pos": [0.2, 0.615, 0.54]},
            {"role": "foot_l", "pos": [-0.3, -0.625, 0.67]},
            {"role": "foot_r", "pos": [0.3, -0.625, 0.67]},
        ],
    },
}


def build():
    plinth = s3d.box("body", 1540, 1040, 150)          # z 0..150
    plinth = s3d.cut(plinth, s3d.at(s3d.box("fork_slot", 260, 1200, 130),
                                    x=-220, z=10),
                     s3d.at(s3d.box("fork_slot", 260, 1200, 130), x=220, z=10))
    body = plinth
    for y in (-490, 490):                              # front/back walls
        body = s3d.join(body, s3d.at(s3d.box("tub_wall", 1540, 60, 1040),
                                     y=y, z=TUB_Z0))
    for x in (-740, 740):                              # side walls
        body = s3d.join(body, s3d.at(s3d.box("tub_wall", 60, 1040, 1040),
                                     x=x, z=TUB_Z0))
    for y in (-380, -190, 0, 190, 380):                # side ribs, proud to x 800
        body = s3d.join(body, s3d.at(s3d.box("rib", 30, 80, 940), x=-785, y=y, z=200))
        body = s3d.join(body, s3d.at(s3d.box("rib", 30, 80, 940), x=785, y=y, z=200))
    for x in (-380, -190, 0, 190, 380):                # front/back ribs, proud to y 550
        body = s3d.join(body, s3d.at(s3d.box("rib", 80, 30, 940), x=x, y=-535, z=200))
        body = s3d.join(body, s3d.at(s3d.box("rib", 80, 30, 940), x=x, y=535, z=200))
    body = s3d.join(body, s3d.at(s3d.box("hinge_bar", 1600, 40, 60), y=510, z=1130))
    s3d.material(body, *STEEL)

    # two ribbed lids, closed at z 1190..1250, hinged on the top-rear edge
    lid_l = s3d.box("lid_left", 800, 1060, 40)
    lid_l = s3d.at(lid_l, x=-400, y=0, z=1190)
    for y in (-330, 0, 330):
        lid_l = s3d.join(lid_l, s3d.at(s3d.box("lid_rib", 700, 60, 20),
                                       x=-400, y=y, z=1230))
    s3d.material(lid_l, *STEEL)
    lid_r = s3d.box("lid_right", 800, 1060, 40)
    lid_r = s3d.at(lid_r, x=400, y=0, z=1190)
    for y in (-330, 0, 330):
        lid_r = s3d.join(lid_r, s3d.at(s3d.box("lid_rib", 700, 60, 20),
                                       x=400, y=y, z=1230))
    s3d.material(lid_r, *STEEL)
    # hinge line = body bbox +Y+Z corner (0, 550, 1250): -X flips the lids up-back
    s3d.joint("lid_left", lid_l, on=s3d.bbox(body, "+Y+Z"), axis="-X", range=(0, 135))
    s3d.joint("lid_right", lid_r, on=s3d.bbox(body, "+Y+Z"), axis="-X", range=(0, 135))

    return s3d.assembly("vice_dumpster_hinged", body, lid_l, lid_r)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/vice_dumpster_hinged.glb")
