"""Radio-controlled pond racing yacht on a walnut display cradle."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3820")
HULL_WHITE = ("glossy_plastic", "#F4F4F0")
HULL_BLUE = ("glossy_plastic", "#2357A8")
ALU = ("aluminium", "#C8D0D8")
SAIL = ("fabric", "#F8F8F6")


def build():
    parts = []
    # Walnut display cradle seated at z=0
    for sx in (-1, 1):
        for sy in (-1, 1):
            leg = s3d.at(
                s3d.material(s3d.box(f"stand_leg_{sx}_{sy}", 24, 24, 120), *WALNUT),
                x=sx * 180,
                y=sy * 48,
                z=0,
            )
            parts.append(leg)
    for sy in (-1, 1):
        rail = s3d.at(
            s3d.material(s3d.box(f"stand_rail_{sy}", 420, 20, 20), *WALNUT),
            y=sy * 48,
            z=110,
        )
        parts.append(rail)
    for sx in (-1, 1):
        cross = s3d.at(
            s3d.material(s3d.box(f"stand_cross_{sx}", 20, 116, 16), *WALNUT),
            x=sx * 180,
            z=110,
        )
        parts.append(cross)

    # Sleek hull (480 x 140 x 110)
    hull = s3d.at(
        s3d.material(s3d.box("rc_hull", 480, 140, 110), *HULL_WHITE),
        z=126,
    )
    hull_stripe = s3d.at(
        s3d.material(s3d.box("hull_blue_stripe", 484, 144, 24), *HULL_BLUE),
        z=160,
    )
    parts.extend([hull, hull_stripe])

    # Aluminium mast + boom
    with s3d.facets(8):
        mast = s3d.at(
            s3d.material(s3d.cylinder("mast", 14, 540), *ALU),
            x=40,
            z=236,
        )
        boom = s3d.at(
            s3d.material(s3d.cylinder("boom", 12, 220), *ALU),
            x=40,
            z=260,
            ry=90,
        )
        parts.extend([mast, boom])

    # Fabric mainsail and jib
    mainsail = s3d.at(
        s3d.material(s3d.wedge("mainsail", 180, 12, 380, top=20), *SAIL),
        x=-50,
        z=270,
    )
    jib = s3d.at(
        s3d.material(s3d.wedge("jib", 120, 12, 320, top=16), *SAIL),
        x=160,
        z=240,
    )
    parts.extend([mainsail, jib])

    return s3d.assembly("hobby_rc_sailboat_pond_stand", *parts)
