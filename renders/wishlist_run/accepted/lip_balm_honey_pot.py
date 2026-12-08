"""Miniature ceramic honey-pot lip mask jar with oak lid and wooden dipper."""
import sand3d as s3d

WIDTH = 46
DEPTH = 46
HEIGHT = 54

CERAMIC = ("ceramic", "#F0B83A")
OAK = ("oak", "#A67844")


def build():
    with s3d.facets(18):
        # Hollowed ceramic honey-pot body (z=0..42)
        pot_outer = s3d.at(
            s3d.material(s3d.cylinder("honey_pot_body", 46, 42), *CERAMIC),
            z=0,
        )
        pot_cavity = s3d.at(
            s3d.cylinder("honey_pot_cavity", 34, 34),
            z=10,
        )
        pot = s3d.cut(pot_outer, pot_cavity)

        # Oak lid (z=42..50)
        lid = s3d.at(
            s3d.material(s3d.cylinder("oak_lid", 42, 8), *OAK),
            z=42,
        )

        # Tucked wooden honey-dipper stick (z=48..54)
        dipper = s3d.at(
            s3d.material(s3d.cylinder("honey_dipper", 10, 6), *OAK),
            x=10,
            y=6,
            z=48,
        )

    return s3d.assembly("lip_balm_honey_pot", pot, lid, dipper)
