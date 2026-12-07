"""4-tier chrome commercial kitchen metro dry-storage shelf stocked with cans, tubs, and plates."""
import sand3d as s3d

CHROME = ("chrome", "#CCD4DC")
CAN_STEEL = ("brushed_steel", "#B8C0C8")
TUB_WHITE = ("plastic", "#F0EFEA")
PLATE_WHITE = ("ceramic", "#F4F2EC")


def build():
    parts = []
    # 4 cylindrical chrome corner posts (d=28, h=1840, spanning 1220 x 480)
    with s3d.facets(8):
        for sx in (-596, 596):
            for sy in (-226, 226):
                post = s3d.material(s3d.cylinder(f"metro_post_{sx}_{sy}", 28, 1840), *CHROME)
                parts.append(s3d.at(post, x=sx, y=sy, z=0))

    # 4 slatted wire-rib shelves at z=200, z=680, z=1160, z=1640
    for idx, sz in enumerate((200, 680, 1160, 1640), 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"shelf_front_{idx}", 1164, 18, 24), *CHROME), y=-226, z=sz))
        parts.append(s3d.at(s3d.material(s3d.box(f"shelf_back_{idx}", 1164, 18, 24), *CHROME), y=226, z=sz))
        parts.append(s3d.at(s3d.material(s3d.box(f"shelf_left_{idx}", 18, 434, 24), *CHROME), x=-596, z=sz))
        parts.append(s3d.at(s3d.material(s3d.box(f"shelf_right_{idx}", 18, 434, 24), *CHROME), x=596, z=sz))
        for j, rx in enumerate((-450, -270, -90, 0, 90, 270, 450), 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"shelf_rib_{idx}_{j}", 14, 434, 14), *CHROME), x=rx, z=sz + 10))

    # White plastic bulk flour tubs on z=224
    for i, tx in enumerate((-340, 0, 340), 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"flour_tub_{i}", 240, 300, 260), *TUB_WHITE), x=tx, z=224))

    # #10 brushed_steel catering cans on z=704
    with s3d.facets(8):
        for i, cx in enumerate((-400, -200, 0, 200, 400), 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"catering_can_{i}", 156, 176), *CAN_STEEL), x=cx, z=704))

        # Stacked ceramic plate cylinders on z=1184
        for i, px in enumerate((-320, 0, 320), 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"plate_stack_{i}", 240, 160), *PLATE_WHITE), x=px, z=1184))

    return s3d.assembly("diner_dry_storage_metro_rack", *parts)
