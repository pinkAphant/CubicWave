"""Stylized low-fog dry-ice chiller tub with steel hose duct and brass valve."""
import sand3d as s3d

PLASTIC = ("plastic", "#244878")
STEEL = ("steel", "#c4ccd4")
BRASS = ("brass", "#d4a843")
FOG = ("snow", "#e8f4fa")


def build():
    parts = []
    # Insulated low-fog chiller tub (720 x 640 x 420)
    tub_outer = s3d.at(s3d.material(s3d.box("chiller_tub", 720, 640, 420), *PLASTIC), z=0)
    tub_cut = s3d.at(s3d.box("chiller_tub_cut", 640, 560, 360), z=80)
    parts.append(s3d.cut(tub_outer, tub_cut))

    # White dry-ice fog mound inside tub
    parts.append(s3d.at(s3d.material(s3d.box("dry_ice_fog_mound", 620, 540, 120), *FOG), z=80))

    # Steel dryer hose duct rising from rear-right corner
    with s3d.facets(12):
        duct = s3d.at(s3d.material(s3d.cylinder("steel_dryer_hose", 140, 400), *STEEL), x=240, y=200, z=420)
        # Brass drain valve on front face
        valve = s3d.at(s3d.material(s3d.cylinder("brass_drain_valve", 48, 60), *BRASS), x=-220, y=-320, z=120, rx=90)
        parts.extend([duct, valve])

    return s3d.assembly("ev_confetti_fog_dry_ice_chiller", *parts)
