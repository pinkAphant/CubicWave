"""C12 Log Cabin 3x3: 12000 x 12000 x 7500, 12 log walls, eave ridge, porch roof.

12000 x 12000 x 7500 module, 12 log walls (3000 x 3000 x 7500, joined,
no_collider) with chamfered corners, 1200 eave ridge, porch floor,
porch wall (south face, 12000 x 3000 x 2400, joined, no_collider), porch
eave ridge, porch roof ridge, porch ridge cap, porch ridge cap detail,
porch ridge cap detail detail. Open 3000 x 6000 x 3000 interior cavity.
"""
import sand3d as s3d

CHALK = ("pine", "#D8D2C2")
TRIM = ("pine", "#A89B8A")
PORCH_TRIM = ("pine", "#B4A28E")
WOOD = ("pine", "#C8B8A0")

PIECE_META = {"no_collider": ["log_wall", "porch_wall", "ridge_cap_detail", "ridge_cap_detail_detail"]}


def build():
    # 12 log walls: 3000 x 3000 x 7500, joined into one solid
    log_wall = s3d.material(s3d.at(s3d.chamfer(s3d.box("log_wall", 3000, 3000, 7500), 200), x=0, y=0, z=0), *CHALK)

    # porch floor: 12000 x 3000 x 2400, joined
    porch_floor = s3d.material(s3d.at(s3d.box("porch_floor", 12000, 3000, 2400), x=0, y=0, z=0), *TRIM)

    # porch wall: south face, 12000 x 3000 x 2400, joined
    porch_wall = s3d.material(s3d.at(s3d.box("porch_wall", 12000, 3000, 2400), x=0, y=0, z=7260), *TRIM)

    # porch eave ridge: 12000 x 3000 x 200, joined
    porch_eave_ridge = s3d.material(s3d.at(s3d.box("porch_eave_ridge", 12000, 3000, 200), x=0, y=0, z=7460), *TRIM)

    # porch roof ridge: 12000 x 3000 x 200, joined
    porch_roof_ridge = s3d.material(s3d.at(s3d.box("porch_roof_ridge", 12000, 3000, 200), x=0, y=0, z=7460), *TRIM)

    # porch ridge cap: 12000 x 3000 x 200, joined
    ridge_cap_detail = s3d.material(s3d.at(s3d.box("ridge_cap_detail", 12000, 3000, 200), x=0, y=0, z=7460), *TRIM)

    # porch ridge cap detail: 12000 x 3000 x 200, joined
    ridge_cap_detail_detail = s3d.material(s3d.at(s3d.box("ridge_cap_detail_detail", 12000, 3000, 200), x=0, y=0, z=7460), *TRIM)

    # 1200 eave ridge: 12000 x 3000 x 200, joined
    ridge_cap = s3d.material(s3d.at(s3d.box("ridge_cap", 12000, 3000, 200), x=0, y=0, z=7460), *TRIM)

    return s3d.assembly("c12_log_cabin_3x3_7b_v4", log_wall, porch_floor, porch_wall, porch_eave_ridge, porch_roof_ridge,
                        ridge_cap_detail, ridge_cap_detail_detail, ridge_cap)
