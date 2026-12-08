"""Tabletop embroidery hoop stand with clamp arm and tension screw."""
import sand3d as s3d

OAK = ("oak", "#B88A56")
LINEN = ("fabric", "#F2ECE0")
BRASS = ("brass", "#D6B04A")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    parts = []
    # Weighted tabletop base seated at z=0
    base = s3d.at(s3d.material(s3d.box("stand_base", 110, 90, 18), *OAK), x=0, y=25, z=0)
    # Vertical post rising from base
    post = s3d.at(s3d.material(s3d.box("stand_post", 24, 24, 140), *OAK), x=0, y=25, z=18)
    # Horizontal clamp arm reaching forward to y=-10
    arm = s3d.at(s3d.material(s3d.box("clamp_arm", 24, 60, 20), *OAK), x=0, y=0, z=130)
    # Clamp jaw holding the hoop
    jaw = s3d.at(s3d.material(s3d.box("clamp_jaw", 36, 24, 36), *STEEL), x=0, y=-24, z=120)
    parts.extend([base, post, arm, jaw])

    with s3d.facets(24):
        # 180 mm oak embroidery hoop (outer d=180, inner d=156, depth=16)
        hoop = s3d.at(
            s3d.material(s3d.tube("embroidery_hoop", 180, 156, 16), *OAK),
            x=0,
            y=-24,
            z=145,
            rx=90,
        )
        # Taut linen fabric disc inside hoop
        fabric = s3d.at(
            s3d.material(s3d.cylinder("linen_fabric", 158, 10), *LINEN),
            x=0,
            y=-19,
            z=145,
            rx=90,
        )
        # Brass tension screw at bottom of hoop (z=55..75)
        screw = s3d.at(
            s3d.material(s3d.box("tension_screw", 16, 16, 20), *BRASS),
            x=0,
            y=-24,
            z=55,
        )
        parts.extend([hoop, fabric, screw])

    return s3d.assembly("embroidery_hoop_stand", *parts)
