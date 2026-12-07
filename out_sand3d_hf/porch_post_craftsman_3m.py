"""Metric 400x400x2400 mm standalone Craftsman tapered porch support column seated at z=0: 840 mm tall battered lower pier clad in grey-brown `rock` (#79756d), 60 mm overhanging chamfered `concrete` (#b8b5ac) cap at z=840..900 mm, tapered square white `birch` (#f3f0e8) upper shaft (260 mm base to 200 mm top), and molded top capital."""
import sand3d as s3d

W, D, H = 400, 400, 2400

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 140.0},
    "colliderMode": "box",
    "root_extras": {
        "propRole": "porch_post_craftsman_3m",
        "socketType": "floor",
        "contactDots": [],
    },
}


def build():
    # 840 mm tall battered lower pier clad in grey-brown rock (#79756d)
    pier = s3d.material(
        s3d.at(s3d.box("body", 400, 400, 840), z=0),
        "concrete",
        color="#79756d",
    )
    # 60 mm overhanging chamfered concrete cap at z=840..900 mm
    cap = s3d.material(
        s3d.at(s3d.box("concrete_cap", 400, 400, 60), z=840),
        "concrete",
        color="#b8b5ac",
    )
    # tapered square white birch upper shaft (260 mm base to 200 mm top)
    shaft = s3d.material(
        s3d.at(s3d.box("birch_shaft", 260, 260, 1460), z=900),
        "birch",
        color="#f3f0e8",
    )
    # molded top capital
    capital = s3d.material(
        s3d.at(s3d.box("top_capital", 320, 320, 240), z=2200),
        "birch",
        color="#f3f0e8",
    )
    return s3d.assembly("porch_post_craftsman_3m", pier, cap, shaft, capital)
