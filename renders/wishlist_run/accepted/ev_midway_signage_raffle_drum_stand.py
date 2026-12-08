"""Stylized low-poly midway raffle drum stand with A-frame cradle and crank."""
import sand3d as s3d

STEEL = ("steel", "#3C4248")
BRASS = ("brass", "#D4A83A")
CRANK = ("painted_metal", "#C83228")


def build():
    parts = []
    # Heavy steel A-frame stand (880 x 680 x 1380 mm)
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"stand_leg_f_{sx}", 48, 48, 620), *STEEL), x=sx * 380, y=-220, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"stand_leg_b_{sx}", 48, 48, 620), *STEEL), x=sx * 380, y=220, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"stand_cradle_{sx}", 48, 520, 48), *STEEL), x=sx * 380, z=600))
        parts.append(s3d.at(s3d.material(s3d.box(f"stand_upright_{sx}", 48, 48, 260), *STEEL), x=sx * 380, z=620))
    parts.append(s3d.at(s3d.material(s3d.box("stand_crossbar", 800, 48, 48), *STEEL), z=240))

    with s3d.facets(12):
        # Rotating perforated brass hexagonal raffle drum
        parts.append(s3d.at(s3d.material(s3d.cylinder("raffle_drum", 420, 420), *BRASS), z=660))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_cap_bot", 460, 36), *BRASS), z=640))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_cap_top", 460, 36), *BRASS), z=1060))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_axle", 48, 880), *STEEL), x=-440, z=860, ry=90))

    # Side crank handle
    parts.append(s3d.at(s3d.material(s3d.box("crank_arm", 24, 24, 160), *CRANK), x=452, z=780))
    parts.append(s3d.at(s3d.material(s3d.box("crank_grip", 60, 48, 48), *CRANK), x=482, z=920))

    return s3d.assembly("ev_midway_signage_raffle_drum_stand", *parts)
