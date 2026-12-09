"""Fortune Teller Crystal Ball Table 580x580x960 mm seated at z=0: draped velvet fringed round table supporting a brass claw stand cradling a glowing scrying sphere."""
import sand3d as s3d

VELVET = ("velvet", "#581C68")
BRASS = ("brass", "#D8A84E")
ORACLE = ("light", "#C888FF")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("table_foot", 340, 40), *BRASS), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_stem", 110, 680), *BRASS), z=40))
        parts.append(s3d.at(s3d.material(s3d.cylinder("table_top", 580, 40), *VELVET), z=720))
        parts.append(s3d.at(s3d.material(s3d.torus("velvet_skirt", 560, 40), *VELVET), z=680))
        parts.append(s3d.at(s3d.material(s3d.cylinder("claw_stand", 120, 60), *BRASS), z=760))
        parts.append(s3d.at(s3d.material(s3d.sphere("scrying_orb", 140), *ORACLE), z=820))
    return s3d.assembly("apothecary_crystal_ball_table", *parts)
