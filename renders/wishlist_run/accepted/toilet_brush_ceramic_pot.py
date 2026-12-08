"""Ribbed ceramic toilet-brush holder with brushed-steel handle and splash guard."""
import sand3d as s3d

CERAMIC = ("ceramic", "#EFECE6")
STEEL = ("brushed_steel", "#B6BEC6")


def build():
    with s3d.facets(20):
        # Hollowed ceramic pot (112 x 112 x 220)
        pot_outer = s3d.at(s3d.cylinder("pot_outer", 112, 220), z=0)
        pot_cav = s3d.at(s3d.cylinder("pot_cav", 92, 204), z=16)
        pot = s3d.at(s3d.material(s3d.cut(pot_outer, pot_cav), *CERAMIC), z=0)

        # Brushed-steel handle stem and splash-guard collar
        stem = s3d.at(s3d.material(s3d.cylinder("brush_stem", 16, 355), *STEEL), z=16)
        collar = s3d.at(s3d.material(s3d.cylinder("splash_collar", 44, 24), *STEEL), z=220)

    return s3d.assembly("toilet_brush_ceramic_pot", pot, stem, collar)
