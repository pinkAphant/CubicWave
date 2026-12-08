import sand3d as s3d

CERAMIC = ("ceramic", "#faf7f2")
POTATO = ("snow", "#f5e9c8")
BUTTER = ("plastic", "#facc15")
STEEL = ("brushed_steel", "#c2c8ce")


def build():
    parts = []
    with s3d.facets(8):
        profile = s3d.poly([(0, 0), (48, 0), (65, 12), (92, 50), (114, 88), (116, 94), (104, 94), (101, 86), (82, 54), (57, 22), (0, 14)])
        parts.append(s3d.material(s3d.revolve("fluted_ceramic_serving_bowl", profile), *CERAMIC))
        mound = s3d.loft("swirled_whipped_potato_mound",
            s3d.at(s3d.circle(150), z=28),
            s3d.at(s3d.circle(142), z=52),
            s3d.at(s3d.circle(105), z=77),
            s3d.at(s3d.circle(52), z=96),
            s3d.at(s3d.circle(12), z=105))
        parts.append(s3d.material(mound, *POTATO))
        parts.append(s3d.at(s3d.material(s3d.sphere("spoon_bowl", 42), *STEEL), x=77, y=55, z=65))
    parts.append(s3d.at(s3d.material(s3d.box("melting_butter_pat", 44, 38, 12), *BUTTER), x=-10, y=-3, z=103, rz=18))
    parts.append(s3d.at(s3d.material(s3d.box("spoon_handle", 14, 70, 10), *STEEL), x=77, y=80, z=71, rx=12))
    return s3d.assembly("thx_mashed_potato_bowl_butter", *parts)
