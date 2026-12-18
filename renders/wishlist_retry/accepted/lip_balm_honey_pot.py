"""Miniature ceramic honey-pot lip mask jar with oak lid and honey dipper."""
import sand3d as s3d

CERAMIC = ("ceramic", "#F0B83A")
OAK = ("oak", "#A67844")


def build():
    with s3d.facets(18):
        # Hollowed ceramic honey-pot body (46x46x40)
        pot_outer = s3d.at(s3d.cylinder("honey_pot_body", 46, 40), z=0)
        pot_cav = s3d.at(s3d.cylinder("honey_pot_cavity", 34, 30), z=10)
        pot = s3d.material(s3d.cut(pot_outer, pot_cav), *CERAMIC)

        # Oak lid seated on top (z=40..48)
        lid = s3d.at(s3d.material(s3d.cylinder("oak_lid", 46, 8), *OAK), z=40)

        # Tucked wooden honey-dipper stick resting across the rim
        dipper = s3d.at(
            s3d.material(s3d.cylinder("honey_dipper_stick", 10, 46), *OAK),
            x=-14,
            y=0,
            z=43,
            ry=90,
        )

    return s3d.assembly("lip_balm_honey_pot", pot, lid, dipper)
