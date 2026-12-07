"""Countertop paper towel stand with roll 150x150x330 mm."""
import sand3d as s3d

OAK = ("oak", "#A67846")
STEEL = ("brushed_steel", "#CFD4DA")
FOAM = ("foam", "#F4F2EC")


def build():
    parts = []
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("oak_base_disc", 150, 24), *OAK), z=0)
        post = s3d.at(s3d.material(s3d.cylinder("center_dowel_post", 26, 272), *OAK), z=24)
        collar = s3d.at(s3d.material(s3d.cylinder("steel_collar", 30, 12), *STEEL), z=286)
        finial = s3d.at(s3d.material(s3d.sphere("steel_finial_knob", 40), *STEEL), z=290)
        # paper towel roll seated on the base, pierced by the post
        roll = s3d.material(s3d.tube("paper_towel_roll", 132, 24, 280), *FOAM)
        roll = s3d.at(roll, z=22)
        parts += [base, post, collar, finial, roll]
    # 10 mm thick loose sheet tab peeling off the roll side
    tab = s3d.material(s3d.box("loose_sheet_tab", 44, 10, 80), *FOAM)
    tab = s3d.at(tab, x=53, z=200)
    parts.append(tab)
    return s3d.assembly("kit_paper_towel_holder", *parts)
