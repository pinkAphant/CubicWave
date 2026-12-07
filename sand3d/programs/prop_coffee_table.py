"""prop_coffee_table: 1100 x 600 x 450 coffee table, 18 kg.

Top slab 1100 x 600 x 30 (z 420..450, 6 mm top chamfer); four 70 x 70 legs
(z 0..420) inset 40 from the ends; one lower shelf 920 x 420 x 22 (z 110..132).
Top `surface` socket at z = 450 -> contactDot role "surface". ONE static `body`.
"""
import sand3d as s3d

W, D, H = 1100, 600, 450
TOP_Z = 450                        # surface socket height

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 18.0},
    "root_extras": {
        "propRole": "coffee_table",
        "socketType": "floor",
        # body bbox centre (authored): (0, 0, 225) mm — the table is centred on y=0
        "contactDots": [
            {"role": "surface", "pos": [0.0, (TOP_Z - 225) / 1000, 0.0]},
        ],
    },
}


def build():
    body = s3d.chamfer(s3d.at(s3d.box("body", 1100, 600, 30), z=420),
                       6, "top")      # join keeps this name
    for sx in (-1, 1):
        for sy in (-1, 1):
            leg = s3d.chamfer(s3d.at(s3d.box("leg", 70, 70, 420),
                                     x=475 * sx, y=235 * sy, z=0), 4, "side")
            body = s3d.join(body, leg)
    shelf = s3d.chamfer(s3d.at(s3d.box("shelf", 920, 420, 22), z=110), 3, "side")
    body = s3d.join(body, shelf)
    return s3d.assembly("prop_coffee_table", body)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_coffee_table.glb")
