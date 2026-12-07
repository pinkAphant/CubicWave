"""prop_dining_table: 1200 x 900 x 750 dining table, 26 kg.

Top slab 1200 x 900 x 35 (z 715..750, 6 mm top chamfer); four 80 x 80 legs
(z 0..715) inset 40; two 960 x 60 x 90 apron rails between the legs
(z 625..715). Top `surface` socket at z = 750. ONE static `body`.
"""
import sand3d as s3d

W, D, H = 1200, 900, 750
TOP_Z = 750                        # surface socket height

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 26.0},
    "root_extras": {
        "propRole": "dining_table",
        "socketType": "floor",
        # body bbox centre (authored): (0, 0, 375) mm — the table is centred on y=0
        "contactDots": [
            {"role": "surface", "pos": [0.0, (TOP_Z - 375) / 1000, 0.0]},
        ],
    },
}


def build():
    body = s3d.chamfer(s3d.at(s3d.box("body", 1200, 900, 35), z=715),
                       6, "top")      # join keeps this name
    for sx in (-1, 1):
        for sy in (-1, 1):
            leg = s3d.chamfer(s3d.at(s3d.box("leg", 80, 80, 715),
                                     x=520 * sx, y=370 * sy, z=0), 5, "side")
            body = s3d.join(body, leg)
    for sy in (-1, 1):
        rail = s3d.chamfer(s3d.at(s3d.box("apron", 960, 60, 90),
                                  y=365 * sy, z=625), 4, "side")
        body = s3d.join(body, rail)
    return s3d.assembly("prop_dining_table", body)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_dining_table.glb")
