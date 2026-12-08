"""wasteland_parts_bin_rack — 940x380x1480 mm workshop louvered steel rack with 18 plastic parts bins seated at z=0.

`steel` (#45494e) upright frame populated with three rows of `plastic` (#2e5a88) blue and (#d4a624) yellow hopper-front organizer bins (`s3d.facets(8)`).
"""
import sand3d as s3d

STEEL = ("steel", "#45494E")
BLUE = ("plastic", "#2E5A88")
YELLOW = ("plastic", "#D4A624")

W, D, H = 940, 380, 1480


def build():
    parts = []
    # Four corner uprights (940 x 380 footprint)
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(
                f"upright_{sx}_{sy}", 40, 40, H), *STEEL),
                x=sx * (W / 2 - 20), y=sy * (D / 2 - 20), z=0))

    # Three shelf tiers with louvered steel front lips
    for i, z in enumerate((120, 560, 1000)):
        parts.append(s3d.at(s3d.material(s3d.box(f"shelf_{i}", W - 80, D - 80, 24), *STEEL), z=z))
        parts.append(s3d.at(s3d.material(s3d.box(f"louver_{i}", W - 80, 16, 60), *STEEL),
                            y=-(D / 2 - 48), z=z + 24))

    # Three rows of six hopper-front organizer bins (3 blue, 3 yellow per row)
    for i, z in enumerate((144, 584, 1024)):
        for j in range(6):
            mat = BLUE if j % 2 == 0 else YELLOW
            x = -350 + j * 140
            parts.append(s3d.at(s3d.material(s3d.box(f"bin_{i}_{j}", 120, 240, 220), *mat),
                                x=x, z=z))
            parts.append(s3d.at(s3d.material(s3d.wedge(
                f"bin_hopper_{i}_{j}", 120, 60, 120), *mat),
                x=x, y=-150, z=z + 50))

    return s3d.assembly("wasteland_parts_bin_rack", *parts)
