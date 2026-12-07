"""plant_stand_corner_3tier_oak — 3-tier staggered corner oak-and-steel stand.

620x620x880mm, corner back at +X/+Y, floor z=0. Black square-tube steel
posts (24x24, steel #2B2F34) with three staggered chamfered oak pads
(250x250x24, oak #A67948) at z=320 (front-left), z=600 (front-right) and
z=880 (rear apex).
"""
import sand3d as s3d

W, D, H = 620, 620, 880
STEEL = ("steel", "#2B2F34")
OAK = ("oak", "#A67948")

POST = 24
PAD = 250
PAD_T = 24
POST_POS = ((-298, 320), (298, -298, 600), (298, 298, 880))  # (x,y,h)


def build():
    parts = []
    posts = [(-298, -298, 340), (298, -298, 620), (298, 298, 880)]
    for i, (px, py, h) in enumerate(posts):
        parts.append(s3d.material(
            s3d.at(s3d.box("post_%d" % i, POST, POST, h), x=px, y=py, z=0),
            *STEEL))
    # base rails chaining the three columns into one assembly
    parts.append(s3d.material(
        s3d.at(s3d.box("base_rail_front", 600, 20, 20), x=0, y=-298, z=20),
        *STEEL))
    parts.append(s3d.material(
        s3d.at(s3d.box("base_rail_side", 20, 600, 20), x=298, y=0, z=46),
        *STEEL))

    pads = [
        ("pad_front_left", -180, -180, 320 - PAD_T),
        ("pad_front_right", 180, -180, 600 - PAD_T),
        ("pad_rear_apex", 180, 180, 876 - PAD_T),
    ]
    for name, cx, cy, z in pads:
        parts.append(s3d.material(
            s3d.at(s3d.chamfer(s3d.box(name, PAD, PAD, PAD_T), 6,
                               edges="all"), x=cx, y=cy, z=z), *OAK))

    return s3d.assembly("plant_stand_corner_3tier_oak", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/plant_stand_corner_3tier_oak.glb")
