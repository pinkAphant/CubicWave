"""Hand-Turned Stone Herb Mill 680x680x880 mm seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#6E482C")
ROCK = ("rock", "#7C8086")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_foot", 420, 60), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_column", 220, 420), *OAK), z=60))
        parts.append(s3d.at(s3d.material(s3d.cylinder("millstone_trough", 680, 220), *ROCK), z=480))
        parts.append(s3d.at(s3d.material(s3d.cylinder("millstone_wheel", 240, 380), *ROCK), z=500))
    parts.append(s3d.at(s3d.material(s3d.box("handle_arm", 260, 36, 36), *OAK), x=180, z=720))
    parts.append(s3d.at(s3d.material(s3d.box("handle_grip", 40, 40, 120), *OAK), x=290, z=720))
    return s3d.assembly("apothecary_stone_herb_mill", *parts)
