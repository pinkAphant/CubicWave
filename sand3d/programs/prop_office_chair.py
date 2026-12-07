"""prop_office_chair: 560 x 560 x 960 task chair, 12 kg.

Five-star base: five 230 x 44 x 42 arms with d50 casters, radiating at
90/162/234/306/18 deg, tips at r=255 (+25 caster = 280); d540 wire-20 footring
(z 105..125) closes the bbox to 560 x 560; column d80 (z 50..200), gas lift d55
(z 200..380); seat 470 x 470 x 75 (z 380..455); back support 70 x 60 x 180 and
backrest 440 x 55 x 325 (z 635..960). `butt`/`foot_l`/`foot_r` IK dots.
ONE static `body`.
"""
import sand3d as s3d

W, D, H = 560, 560, 960
SEAT_Z = 455                       # seat surface
PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 12.0},
    "root_extras": {
        "propRole": "office_chair",
        "socketType": "floor",
        # body bbox centre (authored): (0, 280, 480) mm
        "contactDots": [
            {"role": "butt", "pos": [0.0, (SEAT_Z - 480) / 1000, 0.0]},
            {"role": "foot_l", "pos": [0.18, (0 - 480) / 1000, (280 - -60) / 1000]},
            {"role": "foot_r", "pos": [-0.18, (0 - 480) / 1000, (280 - -60) / 1000]},
        ],
    },
}


def build():
    body = None
    for angle in (90, 162, 234, 306, 18):
        arm = s3d.at(s3d.box("body" if angle == 90 else "base_arm", 230, 44, 42),
                     x=115, z=30)  # join keeps the first arm's name
        caster = s3d.at(s3d.cylinder("caster", 50, 50), x=255, z=0)
        leg = s3d.join(arm, caster)
        leg = s3d.transform(leg, rz=angle)
        body = leg if body is None else s3d.join(body, leg)
    footring = s3d.at(s3d.torus("footring", 540, 20), z=105)
    body = s3d.join(body, footring)
    column = s3d.at(s3d.cylinder("column", 80, 150), z=50)
    lift = s3d.at(s3d.cylinder("gas_lift", 55, 180), z=200)
    seat = s3d.at(s3d.chamfer(s3d.box("seat", 470, 470, 75), 20, "top"), z=380)
    support = s3d.at(s3d.box("back_support", 70, 60, 180), y=210, z=455)
    backrest = s3d.at(s3d.chamfer(s3d.box("backrest", 440, 55, 325), 20, ["top", "side"]),
                      y=227, z=635)
    body = s3d.join(body, column, lift, seat, support, backrest)
    return s3d.assembly("prop_office_chair", body)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_office_chair.glb")
