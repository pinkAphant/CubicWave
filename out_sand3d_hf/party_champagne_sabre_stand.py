import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 480, 120, 160
OAK = ("oak", "#5c3a21")
STEEL = ("brushed_steel", "#dce2e8")
BRASS = ("brass", "#d4a843")


def build():
    parts = [s3d.at(s3d.material(s3d.box("oak_cradle_base", 480, 120, 16), *OAK), z=0)]
    for x in (-145, 115):
        parts.append(s3d.at(s3d.material(s3d.box("oak_display_post", 24, 34, 80), *OAK), x=x, z=16))
        parts.append(s3d.at(s3d.material(s3d.box("oak_cradle_saddle", 54, 50, 16), *OAK), x=x, z=96))
    blade_profile = s3d.poly([(-175, 0), (202, 0), (240, 14), (196, 22), (-175, 30)])
    blade = s3d.at(s3d.material(s3d.extrude("curved_sabre_blade", blade_profile, 10), *STEEL), y=-5, z=112)
    parts.append(blade)
    parts.append(s3d.at(s3d.material(s3d.box("brass_cross_guard", 14, 82, 52), *BRASS), x=-181, z=108))
    parts.append(s3d.at(s3d.material(s3d.box("brass_sabre_grip", 62, 26, 26), *BRASS), x=-207, z=108))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("brass_pommel", 34, 18), *BRASS), x=-231, y=0, z=104, ry=90))
    return s3d.assembly("party_champagne_sabre_stand", *parts)
