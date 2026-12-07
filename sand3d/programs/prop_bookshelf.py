"""prop_bookshelf: 1000 x 400 x 2000 oak bookshelf, 35 kg.

Carcass chamfered 6 mm, front opened by one big cut (940 x 360 x 1940,
z 30..1970, back wall 40) giving real shelved cutouts; four 940 x 330 x 25
shelf boards (z 415/800/1185/1570) joined back in, 30 mm reveal at the front.
ONE static `body`.
"""
import sand3d as s3d

W, D, H = 1000, 400, 2000
PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 35.0},
    "root_extras": {
        "propRole": "bookshelf",
        "socketType": "floor",
        "contactDots": [],
    },
}


def build():
    body = s3d.at(s3d.box("body", 1000, 400, 2000), y=200)  # y 0..400, front at y=0
    body = s3d.chamfer(body, 6, ["top", "bottom", "side"])
    cavity = s3d.at(s3d.box("cavity", 940, 360, 1940), y=180, z=30)
    body = s3d.cut(body, cavity)
    body = s3d.chamfer(body, 3, "cavity")
    for z in (415, 800, 1185, 1570):
        board = s3d.at(s3d.box("shelf_board", 940, 330, 25), y=195, z=z)
        body = s3d.join(body, board)
    return s3d.assembly("prop_bookshelf", body)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_bookshelf.glb")
