"""4-shelf brass-trimmed market rack of embossed cookie tins seated at z=0: 640x360x1080 mm.

`walnut` (#4e2f1d) ladder display holding 8 colorful holiday biscuit tins.
"""
import sand3d as s3d

W, D, H = 640, 360, 1080
WALNUT = ("walnut", "#4E2F1D")
BRASS = ("brass", "#D8A84E")
TIN_MATS = [("crimson", "#B81D24"), ("pine", "#1F6B3C"), ("snow", "#F2EFE8"), ("gold", "#E0B23C")]

SHELF_Z = (120, 380, 640, 900)


def build():
    parts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.material(s3d.at(s3d.box(f"post_{sx}_{sy}", 40, 40, H), x=sx * (W / 2 - 20), y=sy * (D / 2 - 20), z=0), *WALNUT))
    for i, z in enumerate(SHELF_Z):
        parts.append(s3d.material(s3d.at(s3d.box(f"shelf_{i}", W - 80, D - 80, 24), z=z), *WALNUT))
        for j, tx in enumerate((-210, 0, 210)):
            name, col = TIN_MATS[(i + j) % 4]
            with s3d.facets(8):
                parts.append(s3d.material(s3d.at(s3d.cylinder(f"tin_{i}_{j}", 150, 90), x=tx, y=0, z=z + 24), "painted_metal", col))
    return s3d.assembly("wf_euro_spiced_cookie_tin_rack", *parts)
