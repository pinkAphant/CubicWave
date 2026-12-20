"""Classic painted ceramic garden gnome with tall red pointed hat and white beard."""
import sand3d as s3d

TUNIC = ("ceramic", "#1F5E3B")
HAT = ("ceramic", "#D42626")
BEARD = ("snow", "#F6F6F2")
NOSE = ("birch", "#F2C5A5")
LANTERN = ("light", "#FFD866")

WIDTH = 180
DEPTH = 160
HEIGHT = 380


def build():
    parts = []
    # Flared ceramic tunic base seated at z=0
    with s3d.facets(8):
        tunic = s3d.at(
            s3d.material(s3d.cone("gnome_tunic", 140, 170, d2=76), *TUNIC),
            x=0,
            y=10,
            z=0,
        )
        parts.append(tunic)

    with s3d.facets(6):
        beard = s3d.at(
            s3d.material(s3d.cone("gnome_beard", 88, 120, d2=24), *BEARD),
            x=0,
            y=-34,
            z=110,
        )
        parts.append(beard)

    with s3d.facets(8):
        head = s3d.at(
            s3d.material(s3d.sphere("gnome_head", 76), *NOSE),
            x=0,
            y=-20,
            z=160,
        )
        parts.append(head)

        nose = s3d.at(
            s3d.material(s3d.sphere("gnome_nose", 34), *NOSE),
            x=0,
            y=-54,
            z=186,
        )
        parts.append(nose)

    # Tall red pointed hat reaching z=380
    with s3d.facets(8):
        hat = s3d.at(
            s3d.material(s3d.cone("gnome_hat", 104, 190, d2=8), *HAT),
            x=0,
            y=6,
            z=190,
        )
        parts.append(hat)

    # Glowing lantern held at side
    with s3d.facets(6):
        lantern = s3d.at(
            s3d.material(s3d.box("gnome_lantern_glow", 36, 36, 44), *LANTERN),
            x=68,
            y=-14,
            z=98,
        )
        parts.append(lantern)

    return s3d.assembly("cozy_garden_gnome_classic_red", *parts)
