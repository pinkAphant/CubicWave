"""Pedestal cake stand with a frosted Buche de Noel at z=0."""
import sand3d as s3d

CERAMIC = ("ceramic", "#faf7f2")
OAK = ("oak", "#4a2c1a")
SNOW = ("snow", "#faf7f2")


def build():
    with s3d.facets(8):
        foot = s3d.at(s3d.material(s3d.cylinder("pedestal_foot", 140, 18), *CERAMIC), z=0)
        stem = s3d.at(s3d.material(s3d.cylinder("pedestal_stem", 48, 62), *CERAMIC), z=18)
        platter = s3d.at(s3d.material(s3d.cylinder("pedestal_platter", 320, 18), *CERAMIC), z=80)
        log = s3d.at(s3d.material(s3d.cylinder("buche_de_noel_log", 112, 220), *OAK), x=-110, z=139, ry=90)
        cut_end = s3d.at(s3d.material(s3d.cylinder("buche_cut_end", 104, 12), *SNOW), x=108, z=139, ry=90)
        mushrooms = [
            s3d.at(s3d.material(s3d.sphere(f"meringue_mushroom_{index}", 28), *SNOW), x=x_pos, y=-48, z=167)
            for index, x_pos in enumerate((-65, 0, 65))
        ]
    return s3d.assembly("xmas_cake_stand_yule_buche", foot, stem, platter, log, cut_end, *mushrooms)
