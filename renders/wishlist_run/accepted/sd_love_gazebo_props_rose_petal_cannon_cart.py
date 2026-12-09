"""Ceremonial brass rose-petal confetti cannon cart on oak carriage."""
import sand3d as s3d

OAK = ("oak", "#5A3B24")
BRASS = ("brass", "#C99A3B")
BARREL_BRASS = ("brass", "#D6A83A")
PETAL_RED = ("fabric", "#D82238")


def build():
    parts = []
    # Twin spoked brass wheels at z=0 (d=320, rx=90 -> 320x320 in Y/Z)
    with s3d.facets(10):
        for side, wx in [("left", -290), ("right", 290)]:
            wheel = s3d.at(
                s3d.material(s3d.cylinder(f"brass_wheel_{side}", 320, 44), *BRASS),
                x=wx,
                y=0,
                z=160,
                rx=90,
            )
            parts.append(wheel)

    # Oak carriage chassis (680 x 920 x 120 at z=120..240)
    chassis = s3d.at(
        s3d.material(s3d.box("oak_carriage_chassis", 680, 920, 120), *OAK),
        x=0,
        y=0,
        z=120,
    )
    parts.append(chassis)

    # Tilted brass barrel (d=220, len=620, rx=60 -> Y=620, Z=530)
    with s3d.facets(12):
        barrel = s3d.at(
            s3d.material(s3d.cylinder("brass_petal_barrel", 220, 620), *BARREL_BRASS),
            x=0,
            y=-310,
            z=550,
            rx=60,
        )
        parts.append(barrel)

    # Carriage support block connecting chassis to barrel
    support = s3d.at(
        s3d.material(s3d.box("barrel_support_block", 180, 220, 320), *OAK),
        x=0,
        y=0,
        z=240,
    )
    parts.append(support)

    # Fabric petal basket at rear (+Y)
    basket = s3d.at(
        s3d.material(s3d.box("rose_petal_basket", 360, 260, 220), *PETAL_RED),
        x=0,
        y=300,
        z=240,
    )
    parts.append(basket)

    return s3d.assembly("sd_love_gazebo_props_rose_petal_cannon_cart", *parts)
