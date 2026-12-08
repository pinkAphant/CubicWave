"""Stadium peanut vendor's chest-strapped hawker tray packed with 12 peanut bags."""
import sand3d as s3d

ALUM = ("aluminium", "#C4CCD4")
LEATHER = ("leather", "#5A3820")
BAG_RED = ("fabric", "#C82824")
BAG_GOLD = ("fabric", "#E0B432")
BAG_CREAM = ("fabric", "#F0E6D2")


def build():
    parts = []
    # Stadium hawker tray (620 x 480 x 120)
    tray_outer = s3d.at(s3d.material(s3d.box("hawker_tray", 620, 480, 120), *ALUM), z=0)
    tray_cav = s3d.at(s3d.box("hawker_tray_cav", 580, 440, 100), z=20)
    parts.append(s3d.cut(tray_outer, tray_cav))

    # Leather chest strap across front
    strap = s3d.at(s3d.material(s3d.box("chest_strap", 640, 24, 36), *LEATHER), y=-246, z=40)
    parts.append(strap)

    # 12 faceted paper peanut bags (3 x 4 grid)
    with s3d.facets(6):
        for i in range(4):
            for j in range(3):
                bx = -210 + i * 140
                by = -140 + j * 140
                mat = BAG_RED if (i + j) % 2 == 0 else (BAG_GOLD if j == 0 else BAG_CREAM)
                bag = s3d.at(s3d.material(s3d.cylinder(f"peanut_bag_{i}_{j}", 96, 110), *mat), x=bx, y=by, z=20)
                parts.append(bag)

    return s3d.assembly("ev_concession_cart_peanut_vendor_tray", *parts)
