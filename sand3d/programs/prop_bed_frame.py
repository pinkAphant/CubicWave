"""prop_bed_frame: 1500 x 2000 x 750 upholstered bed, 55 kg.

Platform 1500 x 2000 x 220 (y 0..2000, z 0..220); mattress 1420 x 1920 x 290
(z 220..510, 40 mm reveal all round, 25 mm soft top chamfer); headboard
1500 x 70 x 240 (z 510..750, y 1930..2000). `butt` IK dot on the mattress top.
Chamfers are cut per piece at creation; everything joins into ONE part `body`.
"""
import sand3d as s3d

W, D, H = 1500, 2000, 750
MATT_Z, MATT_Y = 510, 990          # mattress top, butt point depth (toward head)

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 55.0},
    "root_extras": {
        "propRole": "bed_frame",
        "socketType": "floor",
        # body bbox centre (authored): (0, 1000, 375) mm
        "contactDots": [
            {"role": "butt", "pos": [0.0, (MATT_Z - 375) / 1000, (1000 - MATT_Y) / 1000]},
        ],
    },
}


def build():
    body = s3d.chamfer(s3d.at(s3d.box("body", 1500, 2000, 220), y=1000, z=0),
                       10, ["top", "side"])       # join keeps this name
    mattress = s3d.chamfer(s3d.at(s3d.box("mattress", 1420, 1920, 290),
                                  y=990, z=220), 25, "top")
    body = s3d.join(body, mattress)
    head = s3d.chamfer(s3d.at(s3d.box("headboard", 1500, 70, 240),
                              y=1965, z=510), 15, ["top", "side"])
    body = s3d.join(body, head)
    return s3d.assembly("prop_bed_frame", body)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_bed_frame.glb")
