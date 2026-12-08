"""Knight Plate Armor Mannequin 680x520x1780 mm seated at z=0: oak cross-base post displaying full steel breastplate, pauldrons, faulds, and greathelm (s3d.facets(10))."""
import sand3d as s3d

OAK = ("oak", "#6E482C")
STEEL = ("steel", "#9AA4AE")
DARK = ("steel", "#3A4048")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.cylinder("stand_foot", 420, 44), *OAK))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_post", 64, 1020), *OAK), z=44))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_arm", 40, 560), *OAK), x=-280, z=980, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("breastplate", 340, 520), *STEEL), z=820))
        parts.append(s3d.at(s3d.material(s3d.sphere("pauldron_l", 190), *STEEL), x=-210, z=1200))
        parts.append(s3d.at(s3d.material(s3d.sphere("pauldron_r", 190), *STEEL), x=210, z=1200))
        parts.append(s3d.at(s3d.material(s3d.cylinder("faulds", 380, 180), *DARK), z=680))
        parts.append(s3d.at(s3d.material(s3d.cylinder("greathelm", 220, 260), *STEEL), z=1340))
        parts.append(s3d.at(s3d.material(s3d.box("visor_slit", 150, 40, 30), *DARK), y=-100, z=1460))
    return s3d.assembly("armor_stand_knight_plate", *parts)
