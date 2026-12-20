"""Stylized low-poly award statuette: football helmet bust on oak plaque."""
import sand3d as s3d

OAK = ("oak", "#7E522E")
BRASS = ("brass", "#D8AE42")
STEEL = ("steel", "#C4CCD4")


def build():
    parts = []
    # Engraved oak plaque plinth (360 x 380 x 76)
    plinth = s3d.at(s3d.material(s3d.box("oak_plaque_plinth", 360, 380, 76), *OAK), z=0)
    parts.append(plinth)

    # Brass faceted gridiron helmet bust (z=76..440)
    with s3d.facets(12):
        neck = s3d.at(s3d.material(s3d.cylinder("brass_neck_collar", 140, 48), *BRASS), z=76)
        shell = s3d.at(s3d.material(s3d.sphere("brass_helmet_shell", 290), *BRASS), z=124)
        parts.extend([neck, shell])

    # Steel facemask bars (front -Y)
    mask_v = s3d.at(s3d.material(s3d.box("steel_facemask_center", 18, 18, 140), *STEEL), y=-142, z=180)
    mask_h1 = s3d.at(s3d.material(s3d.box("steel_facemask_top", 220, 16, 16), *STEEL), y=-146, z=280)
    mask_h2 = s3d.at(s3d.material(s3d.box("steel_facemask_bar_l", 16, 16, 110), *STEEL), x=-70, y=-138, z=180)
    mask_h3 = s3d.at(s3d.material(s3d.box("steel_facemask_bar_r", 16, 16, 110), *STEEL), x=70, y=-138, z=180)
    parts.extend([mask_v, mask_h1, mask_h2, mask_h3])

    return s3d.assembly("ev_award_statuette_football_helmet_bust", *parts)
