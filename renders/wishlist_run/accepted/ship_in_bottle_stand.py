"""Clear horizontal corked bottle with a notched walnut cradle and tiny oak ship."""
import sand3d as s3d

GLASS = ("glass", "#E4F2F8")
WALNUT = ("walnut", "#5C3B24")
OAK = ("oak", "#8C5A32")
FABRIC = ("fabric", "#F2EAD8")
CORK = ("bark", "#9C6B43")

BOTTLE_LEN = 185
BOTTLE_D = 86


def build():
    parts = []
    with s3d.facets(20):
        # Notched walnut cradle seated at z=0
        cradle_base = s3d.at(
            s3d.material(s3d.box("walnut_cradle_base", 110, 64, 14), *WALNUT),
            x=-10,
            z=0,
        )
        cradle_notch_l = s3d.at(
            s3d.material(s3d.box("walnut_cradle_notch_l", 16, 64, 22), *WALNUT),
            x=-52,
            z=14,
        )
        cradle_notch_r = s3d.at(
            s3d.material(s3d.box("walnut_cradle_notch_r", 16, 64, 22), *WALNUT),
            x=32,
            z=14,
        )
        parts.extend([cradle_base, cradle_notch_l, cradle_notch_r])

        # Horizontal glass bottle (d=86, len=185) resting in cradle at z=14
        bottle_body = s3d.at(
            s3d.material(s3d.cylinder("bottle_glass_body", 86, 135), *GLASS),
            x=-92,
            z=57,
            ry=90,
        )
        bottle_shoulder = s3d.at(
            s3d.material(s3d.cone("bottle_glass_shoulder", 86, 32, d2=34), *GLASS),
            x=43,
            z=57,
            ry=90,
        )
        bottle_neck = s3d.at(
            s3d.material(s3d.cylinder("bottle_glass_neck", 34, 18), *GLASS),
            x=75,
            z=57,
            ry=90,
        )
        bottle_cork = s3d.at(
            s3d.material(s3d.cylinder("bottle_cork", 28, 16), *CORK),
            x=93,
            z=57,
            ry=90,
        )
        parts.extend([bottle_body, bottle_shoulder, bottle_neck, bottle_cork])

    # Tiny oak ship inside the bottle
    ship_hull = s3d.at(
        s3d.material(s3d.box("oak_ship_hull", 68, 22, 16), *OAK),
        x=-10,
        z=26,
    )
    ship_mast = s3d.at(
        s3d.material(s3d.box("oak_ship_mast", 8, 8, 48), *OAK),
        x=-10,
        z=42,
    )
    ship_sail = s3d.at(
        s3d.material(s3d.box("fabric_ship_sail", 4, 34, 34), *FABRIC),
        x=-10,
        z=52,
    )
    parts.extend([ship_hull, ship_mast, ship_sail])

    return s3d.assembly("ship_in_bottle_stand", *parts)
