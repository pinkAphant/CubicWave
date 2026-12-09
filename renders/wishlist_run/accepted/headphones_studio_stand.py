"""Over-ear studio monitor headphones hanging on an oak U-arch desk stand."""
import sand3d as s3d

LEATHER = ("leather", "#282A2E")
STEEL = ("brushed_steel", "#9AA2AC")
OAK = ("oak", "#9A6E40")


def build():
    parts = []
    # Oak U-arch desk stand seated at z=0
    base = s3d.at(s3d.material(s3d.box("stand_base", 135, 110, 16), *OAK), z=0)
    post_l = s3d.at(s3d.material(s3d.box("stand_post_l", 18, 18, 200), *OAK), x=-62, z=16)
    post_r = s3d.at(s3d.material(s3d.box("stand_post_r", 18, 18, 200), *OAK), x=62, z=16)
    crossbar = s3d.at(s3d.material(s3d.box("stand_crossbar", 142, 22, 18), *OAK), z=216)
    parts.extend([base, post_l, post_r, crossbar])

    # Brushed steel yokes connecting crossbar to earcups
    yoke_l = s3d.at(s3d.material(s3d.box("yoke_l", 14, 14, 110), *STEEL), x=-78, z=110)
    yoke_r = s3d.at(s3d.material(s3d.box("yoke_r", 14, 14, 110), *STEEL), x=78, z=110)
    parts.extend([yoke_l, yoke_r])

    # Leather earcups (195 mm wide)
    with s3d.facets(20):
        cup_l = s3d.at(s3d.material(s3d.cylinder("earcup_l", 86, 32), *LEATHER), x=-95, z=110, ry=90)
        cup_r = s3d.at(s3d.material(s3d.cylinder("earcup_r", 86, 32), *LEATHER), x=63, z=110, ry=90)
        parts.extend([cup_l, cup_r])

    # Leather padded headband arching over the top to z=255
    band = s3d.at(s3d.material(s3d.box("headband_top", 140, 26, 22), *LEATHER), z=233)
    band_l = s3d.at(s3d.material(s3d.box("headband_l", 22, 26, 45), *LEATHER), x=-64, z=195)
    band_r = s3d.at(s3d.material(s3d.box("headband_r", 22, 26, 45), *LEATHER), x=64, z=195)
    parts.extend([band, band_l, band_r])

    return s3d.assembly("headphones_studio_stand", *parts)
