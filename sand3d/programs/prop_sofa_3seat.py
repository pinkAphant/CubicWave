"""prop_sofa_3seat: 1800 x 800 x 850 three-seat sofa, 48 kg.

Layout (front at -Y, y 0..800): recessed plinth 1680 x 720 x 90 (y 40..760);
two rolled arms 170 x 800 x 560 at x -900..-730 / +730..+900; seat deck
1460 x 760 x 90 (z 90..180); backrest 1460 x 110 x 670 (z 180..850, y
690..800); three seat cushions 470 x 600 x 130 on the deck (z 200..330).
Seat surface z = 330. Chamfers are cut per piece at creation (union bevels
leave sliver triangles that collapse under the exporter's 1 um rounding).
Everything static joins into ONE part `body`.
"""
import sand3d as s3d

W, D, H = 1800, 800, 850
SEAT_Z, SEAT_Y = 330, 340          # seat surface height, seat centre depth

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 48.0},
    "root_extras": {
        "propRole": "sofa_3seat",
        "socketType": "floor",
        # body bbox centre (authored): (0, 400, 425) mm
        "contactDots": [
            {"role": "butt", "pos": [0.0, (SEAT_Z - 425) / 1000, (400 - SEAT_Y) / 1000]},
            {"role": "foot_l", "pos": [0.22, (0 - 425) / 1000, (400 - -60) / 1000]},
            {"role": "foot_r", "pos": [-0.22, (0 - 425) / 1000, (400 - -60) / 1000]},
        ],
    },
}


def build():
    plinth = s3d.chamfer(s3d.at(s3d.box("body", 1680, 720, 90), y=400, z=0),
                         8, "top")            # join keeps this name
    arm_l = s3d.chamfer(s3d.at(s3d.box("arm_l", 170, 800, 560), x=-815, y=400, z=0),
                        16, ["top", "side"])
    arm_r = s3d.chamfer(s3d.at(s3d.box("arm_r", 170, 800, 560), x=815, y=400, z=0),
                        16, ["top", "side"])
    deck = s3d.chamfer(s3d.at(s3d.box("seat_deck", 1460, 760, 90), y=400, z=90),
                       8, "top")
    back = s3d.chamfer(s3d.at(s3d.box("backrest", 1460, 110, 670), y=745, z=180),
                       16, ["top", "side"])
    body = s3d.join(plinth, arm_l, arm_r, deck, back)
    for k in (-1, 0, 1):
        cushion = s3d.chamfer(s3d.at(s3d.box("seat_cushion", 470, 600, 130),
                                     x=500 * k, y=340, z=200), 12, "top")
        body = s3d.join(body, cushion)
    return s3d.assembly("prop_sofa_3seat", body)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_sofa_3seat.glb")
