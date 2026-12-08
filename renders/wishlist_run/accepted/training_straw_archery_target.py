"""Round Straw Archery Target 880x620x1460 mm seated at z=0: oak A-frame tripod stand
holding a coiled sand straw bullseye disc with painted red/white rings."""
import sand3d as s3d

OAK = ("oak", "#785232")
SAND = ("sand", "#D4B878")
RED = ("painted_metal", "#D82828")
WHITE = ("painted_metal", "#F4F6F8")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "target_body",
    "mass_kg": {"target_body": 22.0},
    "root_extras": {"propRole": "training_archery_target", "socketType": "prop", "contactDots": []},
}


def build():
    parts = []
    # A-frame oak tripod stand (spans full 880 mm width)
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"stand_leg_{sx}", 44, 44, 1000), *OAK),
                            x=sx * 418, y=120, z=0, rx=-12))
    parts.append(s3d.at(s3d.material(s3d.box("stand_leg_rear", 44, 44, 1000), *OAK),
                        y=-288, z=0, rx=12))
    parts.append(s3d.at(s3d.material(s3d.box("stand_crossbar", 880, 40, 40), *OAK),
                        y=120, z=520))
    parts.append(s3d.at(s3d.material(s3d.box("target_body", 880, 120, 880), *SAND),
                        y=60, z=580))
    # coiled straw bullseye relief + painted rings on the front face
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("straw_coil_outer", 820, 24), *SAND),
                            y=-2, z=1020, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ring_white", 560, 16), *WHITE),
                            y=-24, z=1020, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ring_red", 340, 16), *RED),
                            y=-36, z=1020, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ring_white_center", 140, 16), *WHITE),
                            y=-48, z=1020, rx=90))
    return s3d.assembly("training_straw_archery_target", *parts)
