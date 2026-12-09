"""Round pedestal harvest table with splayed feet, pine top, and pumpkin tureen."""
import sand3d as s3d

OAK = ("oak", "#6E4728")
PINE = ("pine", "#A87A46")
ORANGE = ("plastic", "#E86A1E")

WIDTH = 1300
DEPTH = 1300
HEIGHT = 760


def build():
    parts = []
    with s3d.facets(10):
        for i, (fx, fy) in enumerate(((0, -320), (0, 320), (-320, 0), (320, 0))):
            foot = s3d.at(s3d.material(s3d.box("splayed_foot_%d" % i, 110, 260, 60), *OAK), x=fx, y=fy, z=0)
            parts.append(foot)
        pedestal = s3d.at(s3d.material(s3d.cylinder("turned_baluster_column", 180, 620), *OAK), z=60)
        collar = s3d.at(s3d.material(s3d.cylinder("pedestal_collar", 260, 60), *OAK), z=640)
        top = s3d.at(s3d.material(s3d.cylinder("circular_pine_tabletop", WIDTH, 80), *PINE), z=680)
        parts.extend([pedestal, collar, top])
        tureen = s3d.at(s3d.material(s3d.sphere("pumpkin_soup_tureen", 260), *ORANGE), z=700)
        parts.append(tureen)
    return s3d.assembly("sd_pilgrim_table_farmhouse_round_set", *parts)
