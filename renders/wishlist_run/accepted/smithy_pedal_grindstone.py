"""Pedal-driven wet grindstone with oak trestle, water tray, and steel crank."""
import sand3d as s3d

OAK = ("oak", "#6E482C")
ROCK = ("rock", "#94989E")
STEEL = ("steel", "#383E46")
WATER = ("water", "#3A7898")


def build():
    parts = []
    # Oak A-frame trestle legs seated at z=0
    for sx in (-360, 360):
        for sy in (-180, 180):
            parts.append(s3d.at(s3d.material(s3d.box(f"trestle_leg_{sx}_{sy}", 56, 56, 420), *OAK), x=sx, y=sy, z=0))
    # Cross beams and water tray
    parts.append(s3d.at(s3d.material(s3d.box("trestle_beam_l", 56, 420, 56), *OAK), x=-360, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("trestle_beam_r", 56, 420, 56), *OAK), x=360, z=360))
    tray = s3d.at(s3d.material(s3d.box("water_tray", 780, 320, 90), *OAK), z=400)
    tray_cav = s3d.at(s3d.box("water_tray_cav", 720, 260, 70), z=430)
    parts.append(s3d.cut(tray, tray_cav))
    parts.append(s3d.at(s3d.material(s3d.box("tray_water", 710, 250, 40), *WATER), z=430))

    # Central steel axle post and 12-facet sandstone grindstone wheel
    parts.append(s3d.at(s3d.material(s3d.box("axle_post", 64, 64, 520), *STEEL), z=420))
    with s3d.facets(12):
        wheel = s3d.at(s3d.material(s3d.cylinder("grindstone_wheel", 340, 120), *ROCK), x=-60, z=850, ry=90)
        parts.append(wheel)

    # Steel crank arm and foot treadle pedal
    parts.append(s3d.at(s3d.material(s3d.box("crank_arm", 24, 24, 160), *STEEL), x=68, y=0, z=850))
    parts.append(s3d.at(s3d.material(s3d.box("crank_grip", 80, 28, 28), *STEEL), x=96, y=0, z=992))
    parts.append(s3d.at(s3d.material(s3d.box("foot_treadle", 220, 120, 24), *STEEL), x=0, y=-220, z=120, rx=-18))
    parts.append(s3d.at(s3d.material(s3d.box("treadle_rod", 20, 20, 320), *STEEL), x=0, y=-180, z=120))

    return s3d.assembly("smithy_pedal_grindstone", *parts)
