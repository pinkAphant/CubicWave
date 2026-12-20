"""White vanity tray with double-ended jade roller and heart gua-sha stone."""
import sand3d as s3d

TRAY = ("ceramic", "#F0EEEA")
JADE = ("marble", "#62B078")
BRASS = ("brass", "#D6B04E")


def build():
    parts = []
    tray = s3d.at(s3d.material(s3d.box("vanity_tray", 165, 115, 12), *TRAY), z=0)
    s3d.chamfer(tray, 4, edges="top")
    parts.append(tray)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("roller_brass_handle", 12, 100), *BRASS), x=-55, y=0, z=18, ry=90))
        parts.append(s3d.at(s3d.material(s3d.sphere("large_jade_roller", 28), *JADE), x=-65, y=0, z=14))
        parts.append(s3d.at(s3d.material(s3d.sphere("small_jade_roller", 20), *JADE), x=45, y=0, z=18))
    heart = s3d.extrude("gua_sha_heart", s3d.poly([(0, -24), (-24, 0), (-24, 14), (-12, 24), (0, 14), (12, 24), (24, 14), (24, 0)]), 12)
    parts.append(s3d.at(s3d.material(heart, *JADE), x=35, y=0, z=12))
    return s3d.assembly("jade_roller_guasha_set", *parts)
