"""Stylized low-poly gridiron helmet award statuette on oak plaque (360x380x440 mm)."""
import sand3d as s3d

OAK = ("oak", "#7E522E")
BRASS = ("brass", "#D8AE42")
STEEL = ("steel", "#C4CCD4")


def build():
    parts = []
    # Engraved oak plaque plinth seated at z=0
    plaque = s3d.at(s3d.material(s3d.box("oak_plaque", 240, 240, 48), *OAK), z=0)
    parts.append(plaque)

    with s3d.facets(12):
        # Brass faceted gridiron helmet dome + rear neck flare
        dome = s3d.at(s3d.material(s3d.dome("brass_helmet_dome", 220, 180), *BRASS), z=48)
        parts.append(dome)

        # Rear neck flare connecting dome to plaque
        neck = s3d.at(s3d.material(s3d.cylinder("helmet_neck_flare", 150, 60), *BRASS), z=48)
        parts.append(neck)

        # Steel facemask bars protruding forward (-Y)
        mask_v = s3d.at(s3d.material(s3d.box("steel_facemask_v", 160, 16, 110), *STEEL), y=-118, z=110)
        mask_h = s3d.at(s3d.material(s3d.box("steel_facemask_h", 180, 16, 16), *STEEL), y=-122, z=155)
        parts.extend([mask_v, mask_h])

    return s3d.assembly("ev_award_statuette_football_helmet_bust", *parts)
