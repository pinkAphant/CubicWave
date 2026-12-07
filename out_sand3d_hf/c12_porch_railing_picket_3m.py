"""C12 3000x140x950 mm suburban white `birch` (#f3f0e8) porch picket railing span seated at z=0.

Two 120x120 mm end newel posts with pyramidal caps, molded top cap rail, bottom
shoe rail at z=90 mm, and 18 evenly spaced 35x35 mm square vertical pickets.
"""
import sand3d as s3d

W, D, H = 3000, 140, 950
POST = 120

WHITE = ("birch", "#f3f0e8")

PIECE_META = {
    "dynamic_root": False,
    "root_node": "newel_post_w",
    "mass_kg": {"newel_post_w": 24.0},
    "root_extras": {"propRole": "porch_railing", "socketType": "tile", "contactDots": []},
}


def build():
    parts = []

    # end newel posts with caps
    for sx in (-1, 1):
        tag = "w" if sx < 0 else "e"
        parts.append(s3d.material(
            s3d.at(s3d.box(f"newel_post_{tag}", POST, POST, 920),
                   x=sx * (W / 2 - POST / 2), z=0), *WHITE))
        parts.append(s3d.material(
            s3d.at(s3d.box(f"post_cap_{tag}", POST, D, 30),
                   x=sx * (W / 2 - POST / 2), z=920), *WHITE))

    # molded top cap rail and bottom shoe rail between the posts
    parts.append(s3d.material(
        s3d.at(s3d.box("cap_rail", W - 2 * POST, 80, 40), z=880), *WHITE))
    parts.append(s3d.material(
        s3d.at(s3d.box("shoe_rail", W - 2 * POST, 40, 60), z=90), *WHITE))

    # 18 square vertical pickets
    for k in range(18):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"picket_{k:02d}", 35, 35, 730), x=-1275 + 150 * k, z=150), *WHITE))

    return s3d.assembly("c12_porch_railing_picket_3m", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_porch_railing_picket_3m.glb")
