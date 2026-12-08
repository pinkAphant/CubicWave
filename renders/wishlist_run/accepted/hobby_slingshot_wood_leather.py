"""Carved hardwood Y-fork slingshot with latex bands and leather pouch on stand."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3820")
RUBBER = ("rubber", "#FFCA3A")
LEATHER = ("leather", "#6E3820")
OAK = ("oak", "#9C6B3B")


def build():
    parts = []
    # Oak display stand seated at z=0
    with s3d.facets(8):
        stand_base = s3d.at(s3d.material(s3d.cylinder("slingshot_stand_base", 84, 16), *OAK), z=0)
        stand_post = s3d.at(s3d.material(s3d.cylinder("slingshot_stand_post", 24, 110), *OAK), z=16)
        parts.extend([stand_base, stand_post])

    # Hardwood Y-fork slingshot (120 x 85 x 195 mm)
    handle = s3d.at(s3d.material(s3d.box("slingshot_handle", 22, 22, 96), *WALNUT), z=120)
    prong_l = s3d.at(s3d.material(s3d.box("slingshot_prong_l", 18, 18, 84), *WALNUT), x=-36, z=180, ry=-24)
    prong_r = s3d.at(s3d.material(s3d.box("slingshot_prong_r", 18, 18, 84), *WALNUT), x=36, z=180, ry=24)
    parts.extend([handle, prong_l, prong_r])

    # Leather pouch and yellow latex bands
    pouch = s3d.at(s3d.material(s3d.box("leather_pouch", 44, 12, 26), *LEATHER), y=14, z=148)
    band_l = s3d.at(s3d.material(s3d.box("latex_band_l", 10, 10, 56), *RUBBER), x=-38, y=-4, z=142, ry=-22)
    band_r = s3d.at(s3d.material(s3d.box("latex_band_r", 10, 10, 56), *RUBBER), x=38, y=-4, z=142, ry=22)
    parts.extend([pouch, band_l, band_r])

    return s3d.assembly("hobby_slingshot_wood_leather", *parts)
