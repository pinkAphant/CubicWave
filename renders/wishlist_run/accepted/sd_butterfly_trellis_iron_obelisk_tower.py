"""Wrought-iron spring garden obelisk with three collars and wisteria."""
import sand3d as s3d

WIDTH = 480
DEPTH = 480
HEIGHT = 1980
IRON = ("steel", "#384E3C")
WISTERIA = ("plastic", "#C898E8")


def build():
    parts = []
    for i, (x, y) in enumerate(((-220, -220), (220, -220), (-220, 220), (220, 220))):
        parts.append(s3d.at(s3d.material(s3d.box("obelisk_foot_%d" % i, 40, 40, 20), *IRON), x=x, y=y, z=0))
    for i, (x, y) in enumerate(((-220, -220), (220, -220), (-220, 220), (220, 220))):
        parts.append(s3d.at(s3d.material(s3d.box("obelisk_leg_%d" % i, 24, 24, 1760), *IRON), x=x, y=y, z=20))
    for i, z in enumerate((420, 880, 1340)):
        parts.append(s3d.at(s3d.material(s3d.box("obelisk_ring_%d" % i, 440, 440, 20), *IRON), z=z))
    parts.append(s3d.at(s3d.material(s3d.box("obelisk_crown", 440, 440, 24), *IRON), z=1780))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("obelisk_finial", 100), *IRON), z=1880))
    for i, (x, y, z) in enumerate(((-220, -220, 200), (220, -220, 650), (-220, 220, 1100), (220, 220, 1500))):
        parts.append(s3d.at(s3d.material(s3d.box("wisteria_bud_%d" % i, 70, 70, 120), *WISTERIA), x=x, y=y, z=z))
    return s3d.assembly("sd_butterfly_trellis_iron_obelisk_tower", *parts)
