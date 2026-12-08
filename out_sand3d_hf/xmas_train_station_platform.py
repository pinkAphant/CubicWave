import sand3d as s3d

BASE_W, BASE_D, BASE_H = 360, 220, 18
SNOW = ("snow", "#faf7f2")
RED = ("painted_metal", "#b82525")
OAK = ("oak", "#7a4e2d")
LIGHT = ("light", "#ffe45e")
DARK = ("painted_metal", "#30383b")


def build():
    base = s3d.at(s3d.material(s3d.box("snow_cobblestone_foundation", BASE_W, BASE_D, BASE_H), *SNOW), z=0)
    depot = s3d.at(s3d.material(s3d.box("red_depot_walls", 190, 108, 132), *RED), x=38, y=35, z=18)
    doorway = s3d.at(s3d.box("doorway_cutter", 54, 30, 92), x=38, y=-19, z=18)
    depot = s3d.cut(depot, doorway)
    door = s3d.at(s3d.material(s3d.box("oak_station_door", 44, 10, 82), *OAK), x=38, y=-24, z=18)
    roof_profile = s3d.poly([(-112, 0), (0, 58), (112, 0), (112, 12), (0, 70), (-112, 12)])
    roof = s3d.at(s3d.material(s3d.extrude("oak_gabled_depot_roof", roof_profile, 130), *OAK), x=38, y=100, z=140, rx=90)
    platform = s3d.at(s3d.material(s3d.box("oak_canopy_platform", 336, 62, 16), *OAK), y=-70, z=18)
    canopy = s3d.at(s3d.material(s3d.box("red_platform_canopy", 270, 64, 12), *RED), x=20, y=-62, z=119)
    posts = [s3d.at(s3d.material(s3d.box("canopy_post_%d" % i, 12, 12, 85), *OAK), x=x, y=-86, z=34) for i, x in enumerate((-105, 135))]
    with s3d.facets(8):
        clock = s3d.at(s3d.material(s3d.cylinder("illuminated_clock_face", 48, 10), *LIGHT), x=38, y=-20, z=105, rx=90)
        lamp_post = s3d.at(s3d.material(s3d.cylinder("miniature_lamppost", 12, 164), *DARK), x=-145, y=-55, z=34)
        lamp = s3d.at(s3d.material(s3d.cylinder("lamppost_glowing_lantern", 34, 34), *LIGHT), x=-145, y=-55, z=198)
        lamp_cap = s3d.at(s3d.material(s3d.cone("lamppost_cap", 44, 8), *DARK), x=-145, y=-55, z=232)
    hand = s3d.at(s3d.material(s3d.box("clock_hand", 10, 10, 16), *DARK), x=38, y=-30, z=124)
    return s3d.assembly("xmas_train_station_platform", base, depot, door, roof, platform, canopy, *posts, clock, lamp_post, lamp, lamp_cap, hand)
