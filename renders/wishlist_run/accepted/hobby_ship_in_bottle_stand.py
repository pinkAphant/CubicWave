"""Glass bottle on wooden cradle containing a three-masted miniature galleon."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3820")
GLASS = ("glass", "#D8EEF4")
BARK = ("bark", "#B58352")
OAK = ("oak", "#8A5A30")
FABRIC = ("fabric", "#F6F2E8")


def build():
    parts = []
    # Walnut cradle base seated at z=0
    cradle_base = s3d.at(s3d.material(s3d.box("cradle_base", 240, 100, 18), *WALNUT), z=0)
    parts.append(cradle_base)
    for sx in (-1, 1):
        cradle_arm = s3d.at(
            s3d.material(s3d.box(f"cradle_arm_{sx}", 24, 100, 42), *WALNUT),
            x=sx * 96,
            z=18,
        )
        parts.append(cradle_arm)

    # Horizontal glass bottle (d=100, len=200) resting in cradle at z=18..118
    with s3d.facets(8):
        bottle_body = s3d.at(
            s3d.material(s3d.cylinder("glass_bottle_body", 100, 160), *GLASS),
            x=-100,
            z=68,
            ry=90,
        )
        bottle_neck = s3d.at(
            s3d.material(s3d.cylinder("glass_bottle_neck", 44, 40), *GLASS),
            x=60,
            z=68,
            ry=90,
        )
        cork = s3d.at(
            s3d.material(s3d.cylinder("bottle_cork", 36, 24), *BARK),
            x=100,
            z=68,
            ry=90,
        )
        parts.extend([bottle_body, bottle_neck, cork])

    # Miniature galleon inside the bottle
    hull = s3d.at(s3d.material(s3d.box("galleon_hull", 120, 28, 22), *OAK), x=-10, z=24)
    parts.append(hull)
    with s3d.facets(6):
        for i, mx in enumerate((-40, -10, 20)):
            mast = s3d.at(
                s3d.material(s3d.cylinder(f"galleon_mast_{i}", 8, 56), *OAK),
                x=mx,
                z=46,
            )
            sail = s3d.at(
                s3d.material(s3d.box(f"galleon_sail_{i}", 24, 6, 28), *FABRIC),
                x=mx,
                z=62,
            )
            parts.extend([mast, sail])

    return s3d.assembly("hobby_ship_in_bottle_stand", *parts)
