"""prop_chair_wood: 480 x 500 x 880 oak side chair, 7 kg.

Seat 480 x 500 x 35 (z 440..475, full 500 depth); four 42 x 42 legs (z 0..440)
at y 40 / 460; two back posts 42 x 42 x 405 (z 475..880) on the back legs;
top rail 480 x 40 x 120 (z 760..880) and mid slat 480 x 30 x 90 (z 600..690).
`butt`/`foot_l`/`foot_r` IK dots. ONE static `body`; chamfers per piece.
"""
import sand3d as s3d

W, D, H = 480, 500, 880
SEAT_Z, BUTT_Y, FOOT_Y = 475, 300, -50

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 7.0},
    "root_extras": {
        "propRole": "chair_wood",
        "socketType": "floor",
        # body bbox centre (authored): (0, 250, 440) mm
        "contactDots": [
            {"role": "butt", "pos": [0.0, (SEAT_Z - 440) / 1000, (250 - BUTT_Y) / 1000]},
            {"role": "foot_l", "pos": [0.18, (0 - 440) / 1000, (250 - FOOT_Y) / 1000]},
            {"role": "foot_r", "pos": [-0.18, (0 - 440) / 1000, (250 - FOOT_Y) / 1000]},
        ],
    },
}


def build():
    body = s3d.chamfer(s3d.at(s3d.box("body", 480, 500, 35), y=250, z=440),
                       5, ["top", "side"])       # join keeps this name
    for sx in (-1, 1):
        for sy in (40, 460):
            leg = s3d.chamfer(s3d.at(s3d.box("leg", 42, 42, 440),
                                     x=198 * sx, y=sy, z=0), 3, "side")
            body = s3d.join(body, leg)
    for sx in (-1, 1):
        post = s3d.chamfer(s3d.at(s3d.box("back_post", 42, 42, 405),
                                  x=198 * sx, y=460, z=475), 3, "side")
        body = s3d.join(body, post)
    top_rail = s3d.chamfer(s3d.at(s3d.box("back_rail_top", 480, 40, 120),
                                  y=455, z=760), 4, "top")
    body = s3d.join(body, top_rail)
    slat = s3d.chamfer(s3d.at(s3d.box("back_slat", 480, 30, 90),
                              y=458, z=600), 4, "top")
    body = s3d.join(body, slat)
    return s3d.assembly("prop_chair_wood", body)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_chair_wood.glb")
